#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file, make_response
from werkzeug.middleware.proxy_fix import ProxyFix
import vlabel_simple
import io
import zipfile
import threading
import time
import requests
from datetime import datetime
from translations import get_text, get_available_languages

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "vlabel2025")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Password per accesso - supporta multiple password
VALID_PASSWORDS = [
    "vlabel-6392XT",
    "vlabel-demo",
    os.environ.get("APP_PASSWORD", "vlabel-6392XT")
]

@app.route('/')
def index():
    if 'authenticated' in session:
        # Check if login is older than 4 days
        if check_login_expiry():
            return redirect(url_for('dashboard'))
        else:
            # Force logout if expired
            session.pop('authenticated', None)
            session.pop('login_timestamp', None)
    lang = session.get('language', 'it')
    return render_template('landing.html', 
                         get_text=get_text, 
                         lang=lang, 
                         languages=get_available_languages(),
                         timestamp=int(time.time()))

@app.route('/login', methods=['POST'])
def login():
    # Accesso diretto senza password
    session['authenticated'] = True
    session['login_timestamp'] = time.time()
    return redirect(url_for('dashboard'))

@app.route('/privacy')
def privacy():
    lang = session.get('language', 'it')
    return render_template('privacy.html', 
                         get_text=get_text, 
                         lang=lang, 
                         languages=get_available_languages(),
                         timestamp=int(time.time()))

@app.route('/set_language/<lang>')
def set_language(lang):
    if lang in get_available_languages():
        session['language'] = lang
    return redirect(request.referrer or url_for('index'))

def check_login_expiry():
    """Check if login is still valid (within 4 days)"""
    if 'login_timestamp' not in session:
        return False
    
    login_time = session['login_timestamp']
    current_time = time.time()
    four_days_in_seconds = 4 * 24 * 60 * 60  # 4 days in seconds
    
    return (current_time - login_time) < four_days_in_seconds

@app.route('/logout')
def logout():
    session.pop('authenticated', None)
    session.pop('login_timestamp', None)
    return redirect(url_for('index'))

# Keep-alive endpoint
@app.route('/ping')
def ping():
    return jsonify({
        'status': 'alive',
        'timestamp': datetime.now().isoformat(),
        'message': 'VLabel app is running'
    })

# Keep-alive function che fa ping ogni 5 minuti
def keep_alive():
    while True:
        try:
            time.sleep(300)  # 5 minuti
            url = f"https://{os.environ.get('REPLIT_DEV_DOMAIN', 'localhost:5000')}/ping"
            requests.get(url, timeout=10)
            print(f"[{datetime.now()}] Keep-alive ping sent")
        except Exception as e:
            print(f"[{datetime.now()}] Keep-alive error: {e}")

# Avvia keep-alive in background
if os.environ.get('REPLIT_DEV_DOMAIN'):
    keep_alive_thread = threading.Thread(target=keep_alive, daemon=True)
    keep_alive_thread.start()
    print("Keep-alive system started - app will stay awake!")

@app.route('/dashboard')
def dashboard():
    if 'authenticated' not in session:
        return redirect(url_for('index'))
    
    # Check if login is expired (4 days)
    if not check_login_expiry():
        session.pop('authenticated', None)
        session.pop('login_timestamp', None)
        return redirect(url_for('index'))
    
    lang = session.get('language', 'it')
    return render_template('dashboard.html', 
                         get_text=get_text, 
                         lang=lang, 
                         languages=get_available_languages(),
                         timestamp=int(time.time()))




@app.route('/verify_credentials', methods=['POST'])
def verify_credentials():
    """Verifica solo le credenziali senza elaborare etichette"""
    if 'authenticated' not in session or not check_login_expiry():
        return jsonify({'success': False, 'error': 'Sessione scaduta'})
    
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'success': False, 'error': 'Email e password richiesti'})
        
        # Test semplice connessione Gmail
        from label_processor import VintedLabelProcessor
        processor = VintedLabelProcessor()
        
        # Solo test connessione
        if processor.connect_gmail(email, password):
            processor.disconnect_gmail()
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'error': 'Credenziali non valide'})
            
    except Exception as e:
        return jsonify({'success': False, 'error': f'Errore di connessione: {str(e)}'})

@app.route('/check_labels', methods=['POST'])
def check_labels():
    if 'authenticated' not in session or not check_login_expiry():
        return jsonify({'error': 'Sessione scaduta'}), 401
    
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        days = int(data.get('days', 7))
        
        if not email or not password:
            return jsonify({'error': 'Email e password richiesti'}), 400
        
        # Usa la funzione per verificare le etichette
        labels = vlabel_simple.verifica_etichette(email, password, days)
        
        # Salva i dati in sessione per il download
        session['gmail_email'] = email
        session['gmail_password'] = password
        session['search_days'] = days
        
        return jsonify({
            'success': True,
            'count': len(labels),
            'labels': [{'name': label['product_name'], 'filename': label['filename']} for label in labels]
        })
        
    except Exception as e:
        return jsonify({'error': f'Errore: {str(e)}'}), 500

@app.route('/download_zip', methods=['POST'])
def download_zip_post():
    print(f"🔍 DOWNLOAD REQUEST: session authenticated = {'authenticated' in session}")
    
    if 'authenticated' not in session or not check_login_expiry():
        print("❌ SESSIONE SCADUTA - redirect to login")
        return redirect(url_for('index'))
    
    try:
        # Recupera i dati dal form
        email = request.form.get('email')
        password = request.form.get('password')
        days = int(request.form.get('days', 7))
        
        print(f"📧 DOWNLOAD RICHIESTO: {email}, giorni: {days}")
        
        if not email or not password:
            print("❌ EMAIL/PASSWORD MANCANTI")
            return jsonify({'error': 'Dati di accesso mancanti'}), 400
        
        # Scarica e processa le etichette  
        print("🔄 INIZIO PROCESSAMENTO ETICHETTE...")
        zip_data, filenames = vlabel_simple.scarica_etichette_zip(email, password, days)
        
        if not zip_data:
            print("❌ NESSUNA ETICHETTA PROCESSATA")
            return jsonify({'error': 'Nessuna etichetta trovata'}), 404
        
        print(f"✅ ZIP CREATO: {len(filenames)} etichette, {len(zip_data)} bytes")
        print(f"📤 DOWNLOAD DIRETTO IMMEDIATO")
        
        # DOWNLOAD DIRETTO - nessun salvataggio temporaneo
        zip_buffer = io.BytesIO(zip_data)
        zip_buffer.seek(0)
        
        filename = f'etichette_vinted_{len(filenames)}_labels.zip'
        
        # Headers per forzare il download
        response = make_response(zip_data)
        response.headers['Content-Type'] = 'application/zip'
        response.headers['Content-Disposition'] = f'attachment; filename="{filename}"'
        response.headers['Content-Length'] = len(zip_data)
        response.headers['Cache-Control'] = 'no-cache'
        
        return response
        
    except Exception as e:
        return jsonify({'error': f'Errore durante il download: {str(e)}'}), 500

@app.route('/download_file')
def download_file():
    if 'authenticated' not in session:
        return redirect(url_for('index'))
        
    temp_file = session.get('temp_zip_file')
    temp_name = session.get('temp_zip_name', 'etichette_vinted.zip')
    
    if not temp_file or not os.path.exists(temp_file):
        return redirect(url_for('dashboard'))
    
    print(f"📤 DOWNLOAD DIRETTO: {temp_file}")
    
    try:
        response = send_file(
            temp_file,
            as_attachment=True,
            download_name=temp_name,
            mimetype='application/zip'
        )
        
        # Cleanup dopo download
        try:
            os.remove(temp_file)
            session.pop('temp_zip_file', None)
            session.pop('temp_zip_name', None)
        except:
            pass
            
        return response
    except Exception as e:
        print(f"❌ ERRORE DOWNLOAD: {e}")
        return redirect(url_for('dashboard'))

@app.route('/download_single', methods=['POST'])
def download_single():
    if 'authenticated' not in session:
        return redirect(url_for('index'))
    
    try:
        # Per ora disabilito il download singolo per non rompere il sistema principale
        return jsonify({'error': 'Download singolo temporaneamente disabilitato'}), 503
            
    except Exception as e:
        return jsonify({'error': f'Errore durante il download: {str(e)}'}), 500

@app.route('/terms')
def terms():
    lang = session.get('language', 'it')
    return render_template('terms.html', 
                         get_text=get_text, 
                         lang=lang, 
                         languages=get_available_languages(),
                         timestamp=int(time.time()))

@app.route('/download-github-package')
def download_github_package():
    """Route speciale per scaricare il package GitHub"""
    try:
        zip_file = 'vlabel_github_package_20251031_195718.zip'
        if os.path.exists(zip_file):
            return send_file(
                zip_file,
                as_attachment=True,
                download_name='vlabel_github_package.zip',
                mimetype='application/zip'
            )
        else:
            return "File non trovato", 404
    except Exception as e:
        return f"Errore: {str(e)}", 500

@app.route('/download-render-package')
def download_render_package():
    """Route per scaricare il package OTTIMIZZATO per Render"""
    try:
        zip_file = 'vlabel_render_20251031_210905.zip'
        if os.path.exists(zip_file):
            return send_file(
                zip_file,
                as_attachment=True,
                download_name='vlabel_render.zip',
                mimetype='application/zip'
            )
        else:
            return "File non trovato", 404
    except Exception as e:
        return f"Errore: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)