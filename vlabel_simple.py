#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import imaplib
import email
from email.header import decode_header
import os
import fitz
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont
import io
import zipfile
import tempfile

def aggiungi_titolo(img, testo, testo_pdf=""):
    draw = ImageDraw.Draw(img)
    
    # Lista di font da provare in ordine di preferenza
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "arial.ttf",
        "DejaVuSans.ttf"
    ]
    
    # Trova il percorso del font disponibile
    font_path = None
    for path in font_paths:
        try:
            test_font = ImageFont.truetype(path, 20)
            font_path = path
            break
        except:
            continue
    
    if font_path is None:
        # Font di default
        font_path = "default"
    
    max_width = img.width - 40  # Margine di 20px per lato
    max_height = 120  # Altezza massima per il testo
    
    # Algoritmo per calcolare la dimensione ottimale del font
    def get_optimal_font_size(text, max_w, max_h, font_path):
        # Inizia con una dimensione grande e riduci fino a che non ci sta
        for size in range(60, 20, -2):  # Da 60 a 20, decrementando di 2
            try:
                if font_path == "default":
                    font = ImageFont.load_default()
                else:
                    font = ImageFont.truetype(font_path, size)
                
                # Prova prima con una sola riga
                bbox = font.getbbox(text)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                
                if text_width <= max_w and text_height <= max_h:
                    return font, [text], size
                
                # Se non ci sta su una riga, prova con due righe
                if len(text.split()) > 1:
                    words = text.split()
                    # Prova diverse divisioni per trovare la migliore
                    for split_point in range(1, len(words)):
                        line1 = " ".join(words[:split_point])
                        line2 = " ".join(words[split_point:])
                        
                        bbox1 = font.getbbox(line1)
                        bbox2 = font.getbbox(line2)
                        w1, h1 = bbox1[2] - bbox1[0], bbox1[3] - bbox1[1]
                        w2, h2 = bbox2[2] - bbox2[0], bbox2[3] - bbox2[1]
                        
                        total_height = h1 + h2 + 8  # 8px tra le righe
                        
                        if w1 <= max_w and w2 <= max_w and total_height <= max_h:
                            return font, [line1, line2], size
            except:
                continue
        
        # Se niente funziona, usa la dimensione minima
        try:
            if font_path == "default":
                font = ImageFont.load_default()
            else:
                font = ImageFont.truetype(font_path, 22)
            return font, [text], 22
        except:
            return ImageFont.load_default(), [text], 22
    
    # Ottieni font e righe ottimali
    font, lines, font_size = get_optimal_font_size(testo, max_width, max_height, font_path)
    print(f"Font ottimizzato: dimensione {font_size}, righe: {len(lines)}")
    
    # Calcola posizione verticale
    if len(lines) > 0:
        line_height = font.getbbox("Ag")[3] - font.getbbox("Ag")[1]
        total_height = len(lines) * line_height + (len(lines) - 1) * 8
        
        if "dhl parcel connect" in testo_pdf.lower():
            start_y = (img.height - total_height) // 2
        else:
            start_y = img.height - total_height - 40
        
        # Disegna ogni riga
        for i, line in enumerate(lines):
            bbox = font.getbbox(line)
            w = bbox[2] - bbox[0]
            x = (img.width - w) // 2
            y = start_y + i * (line_height + 8)
            draw.text((x, y), line, fill="black", font=font)
    
    return img

def scegli_crop(testo, filename):
    testo = testo.replace("\n", " ").replace("\r", " ").strip().lower()
    filename = filename.lower()

    # InPost con QR code - riconoscimento specifico
    has_deposito = "deposito" in testo
    has_numero_ref = "numero riferimento cliente" in testo  
    
    if (has_deposito and has_numero_ref):
        print(f"🎯 RICONOSCIUTA: Etichetta InPost con QR code (deposito + numero riferimento cliente)")
        return [0, 0, 600, 420], "rotate_inpost_qr", False  # Crop e rotazione
    elif ("inpost" in testo and "codice qr" in testo):
        print(f"🎯 RICONOSCIUTA: Etichetta InPost con QR code (fallback)")
        return [0, 0, 600, 420], "rotate_inpost_qr", False
    elif "un po' di nastro adesivo sarà sufficiente" in testo:
        return [50, 500, 550, 900], "rotate", False
    elif "scheda destinatario da inserire all'interno del pacco" in testo:
        return [0, 0, 1200, 400], None, True
    elif "rif" in testo and "inpost" not in testo:
        return [0, 0, 350, 450], None, False
    elif ("poste" in testo or "poste" in filename):
        # Etichette VLOCKERS C/O PIACENZA HUB: layout diverso, rotazione 90° oraria
        if "vlockers c/o piacenza hub" in testo:
            print(f"🎯 RICONOSCIUTA: Etichetta VLOCKERS PIACENZA HUB - rotazione 90° oraria")
            return [0, 0, 500, 500], "rotate_piacenza", False
        return [0, 0, 430, 430], "rotate_poste", False
    elif not testo.strip():  # Caso UPS: nessun testo rilevato
        return [0, 0, 300, 400], None, False
    else:
        return None, None, False

def centra_canvas(img, crop_rect, usa_speciale, canvas_w=1200, canvas_h=1800, rotazione=None):
    # Per InPost QR: ridimensiona l'immagine per essere più compatta
    if rotazione == "rotate_inpost_qr":
        # Riduci le dimensioni dell'etichetta InPost QR del 80% per sfruttare meglio lo spazio
        new_width = int(img.width * 0.8)
        new_height = int(img.height * 0.8)
        img = img.resize((new_width, new_height), Image.LANCZOS)
        print(f"📏 InPost QR ridimensionata: {new_width}x{new_height} (80% dell'originale)")
    
    # Per PIACENZA: ridimensiona al 95% per zoom out
    if rotazione == "rotate_piacenza":
        new_width = int(img.width * 0.95)
        new_height = int(img.height * 0.95)
        img = img.resize((new_width, new_height), Image.LANCZOS)
        print(f"📏 PIACENZA ridimensionata: {new_width}x{new_height} (95% dell'originale)")
    
    if usa_speciale:
        img_ratio = img.width / img.height
        canvas_ratio = canvas_w / canvas_h

        if img_ratio > canvas_ratio:
            new_w = canvas_w
            new_h = int(canvas_w / img_ratio)
        else:
            new_h = canvas_h
            new_w = int(canvas_h * img_ratio)

        img_resized = img.resize((new_w, new_h), Image.LANCZOS)
        canvas = Image.new("RGB", (canvas_w, canvas_h), "white")
        offset_x = (canvas_w - new_w) // 2
        offset_y = (canvas_h - new_h) // 2
        canvas.paste(img_resized, (offset_x, offset_y))
        return canvas
    else:
        canvas = Image.new("RGB", (canvas_w, canvas_h), "white")
        offset_x = (canvas_w - img.width) // 2
        offset_y = (canvas_h - img.height) // 2
        
        # Sposta le etichette Poste ruotate un po' a destra
        if rotazione == "rotate_poste":
            offset_x += 100  # Sposta 100px a destra
        
        # Sposta le etichette PIACENZA a sinistra e in basso
        if rotazione == "rotate_piacenza":
            offset_x -= 400  # Sposta 400px a sinistra
            offset_y += 100  # Sposta 100px in basso
        
        # Sposta le etichette InPost QR a destra per evitare taglio
        if rotazione == "rotate_inpost_qr":
            offset_x += 50  # Sposta 50px a destra per evitare taglio sinistro
            
        canvas.paste(img, (offset_x, offset_y))
        return canvas

def salva_etichetta(raw_pdf, nome_annuncio, filename):
    try:
        doc = fitz.open(stream=raw_pdf, filetype="pdf")
        page = doc[0]
        testo = page.get_text().replace('\n', ' ').replace('\r', ' ').strip().lower()
        
        crop_rect, rotazione, usa_speciale = scegli_crop(testo, filename)

        if crop_rect:
            pix = page.get_pixmap(clip=fitz.Rect(*crop_rect), dpi=300)
        else:
            pix = page.get_pixmap(dpi=300)

        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")

        if rotazione == "rotate":
            img = img.rotate(90, expand=True)
        if crop_rect == [0, 0, 1200, 400]:
            img = img.rotate(90, expand=True)
        
        # ROTAZIONE POSTE PRIMA DEL CANVAS!
        if rotazione == "rotate_poste":
            # Rotazione specifica per etichette Poste: +90 gradi per rendere il codice a barre verticale
            img = img.rotate(90, expand=True)
            print(f"🔄 Etichetta Poste ruotata di 90° per compatibilità stampante termica")
        
        # ROTAZIONE PIACENZA: 90° in senso ORARIO (= -90° o 270°)
        if rotazione == "rotate_piacenza":
            img = img.rotate(-90, expand=True)
            print(f"🔄 Etichetta PIACENZA ruotata di 90° in senso orario")
        
        # ROTAZIONE INPOST QR PRIMA DEL CANVAS!
        if rotazione == "rotate_inpost_qr":
            # Rotazione specifica per etichette InPost con QR: +90 gradi per rendere il QR orizzontale
            img = img.rotate(90, expand=True)
            print(f"🔄 Etichetta InPost QR ruotata di 90° per compatibilità stampante termica")

        img = centra_canvas(img, crop_rect, usa_speciale, rotazione=rotazione)
        
        img = aggiungi_titolo(img, nome_annuncio, testo)

        img_buffer = io.BytesIO()
        img.save(img_buffer, format='PNG')
        doc.close()
        return img_buffer.getvalue()
        
    except Exception as e:
        print(f"Errore processamento PDF {filename}: {e}")
        return None



def scarica_etichette_zip(email_utente, password_app, giorni_da_cercare):
    try:
        IMAP_SERVER = "imap.gmail.com"
        data_inizio = datetime.now() - timedelta(days=giorni_da_cercare)
        # Formato data IMAP con mesi in inglese
        mesi_en = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        data_inizio_str = f"{data_inizio.day:02d}-{mesi_en[data_inizio.month-1]}-{data_inizio.year}"

        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(email_utente, password_app)
        mail.select("inbox")

        # Cerca con tutti i formati di mittente Vinted (con e senza trattino)
        all_email_ids = []
        search_queries = [
            f'(FROM "noreply@vinted.it" SENTSINCE {data_inizio_str})',
            f'(FROM "no-reply@vinted.it" SENTSINCE {data_inizio_str})',
            f'(FROM "noreply@vinted.com" SENTSINCE {data_inizio_str})',
            f'(FROM "no-reply@vinted.com" SENTSINCE {data_inizio_str})',
        ]
        
        for query in search_queries:
            try:
                status, messages = mail.search(None, query)
                if messages[0]:
                    all_email_ids.extend(messages[0].split())
            except:
                pass
        
        # Rimuovi duplicati mantenendo ordine originale
        seen = set()
        email_ids = []
        for eid in all_email_ids:
            if eid not in seen:
                seen.add(eid)
                email_ids.append(eid)
        # Ordina per ID decrescente (più recenti prima) e limita
        email_ids = sorted(email_ids, key=lambda x: int(x), reverse=True)[:100]
        
        print(f"🔍 RICERCA GMAIL: Trovate {len(email_ids)} email da Vinted negli ultimi {giorni_da_cercare} giorni")
        
        # Debug log per tracciare il problema 7->6
        debug_log = []
        debug_log.append(f"=== DEBUG PROCESSAMENTO ETICHETTE ===")
        debug_log.append(f"Trovate {len(email_ids)} email da analizzare")
        
        etichette_processate = []
        email_processate = 0

        for email_id in reversed(email_ids):
            res, msg = mail.fetch(email_id, "(RFC822)")
            for response in msg:
                if isinstance(response, tuple):
                    msg = email.message_from_bytes(response[1])
                    subject = decode_header(msg["Subject"])[0][0]
                    if isinstance(subject, bytes):
                        subject = subject.decode()

                    email_processate += 1
                    print(f"📧 Email {email_processate}/{len(email_ids)}: {subject[:60]}...")

                    if "etichetta digitale" in subject.lower():
                        print(f"   ⏭️ SALTATA: Etichetta digitale")
                        debug_log.append(f"Email {email_processate}: SALTATA digitale - {subject[:50]}")
                        continue

                    try:
                        nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-")
                        nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
                        nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
                        nome_annuncio = " ".join(nome_annuncio.split())
                    except:
                        nome_annuncio = "EtichettaSenzaNome" + datetime.now().strftime("%H%M%S")

                    pdf_trovato = False
                    for part in msg.walk():
                        filename = part.get_filename()
                        if part.get_content_maintype() == 'application' and filename and filename.endswith('.pdf'):
                            if "etichetta digitale" in filename.lower() or "etichetta-digitale" in filename.lower():
                                print(f"   ⏭️ PDF digitale saltato: {filename}")
                                debug_log.append(f"Email {email_processate}: PDF digitale saltato - {filename}")
                                continue  # Salta solo questo PDF, non l'intera email
                            
                            pdf_trovato = True
                            print(f"   📎 PDF trovato: {filename}")
                            
                            try:
                                raw_pdf = part.get_payload(decode=True)
                                if not raw_pdf or len(raw_pdf) < 100:
                                    print(f"   ⚠️ PDF vuoto o troppo piccolo: {len(raw_pdf) if raw_pdf else 0} bytes")
                                    debug_log.append(f"Email {email_processate}: PDF VUOTO - {filename}")
                                    continue
                                    
                                print(f"   📊 Dimensione PDF: {len(raw_pdf)} bytes")
                                
                                # FORZA SEMPRE IL SALVATAGGIO - usa logica semplificata se necessario
                                processed_img = salva_etichetta(raw_pdf, nome_annuncio, filename)
                                debug_log.append(f"Email {email_processate}: TENTATIVO normale - {filename} {'OK' if processed_img else 'FALLITO'}")
                                
                                if not processed_img:
                                    # FALLBACK DIRETTO: Crea PNG base senza processamento complesso
                                    print(f"   🔄 Fallback diretto per: {filename}")
                                    try:
                                        doc = fitz.open(stream=raw_pdf, filetype="pdf")
                                        page = doc[0]
                                        pix = page.get_pixmap(dpi=150)  # DPI basso per sicurezza
                                        img = Image.open(io.BytesIO(pix.tobytes("png")))
                                        
                                        # Salva diretto senza crop/titolo complessi
                                        img_buffer = io.BytesIO()
                                        img.save(img_buffer, format='PNG')
                                        processed_img = img_buffer.getvalue()
                                        doc.close()
                                        print(f"   ✅ FALLBACK RIUSCITO: {len(processed_img)} bytes")
                                        debug_log.append(f"Email {email_processate}: FALLBACK OK - {filename}")
                                    except Exception as fe:
                                        print(f"   ⚠️ Fallback fallito: {fe}")
                                        debug_log.append(f"Email {email_processate}: FALLBACK FALLITO - {filename}: {fe}")
                                        processed_img = None
                                
                                # Salva se abbiamo QUALCOSA
                                if processed_img:
                                    # Crea nome unico usando timestamp se necessario
                                    timestamp = datetime.now().strftime("%H%M%S")
                                    base_name = f"{nome_annuncio}_{timestamp}.png"
                                    final_name = base_name
                                    
                                    # Verifica duplicati con approccio più sicuro
                                    existing_names = [item[1] for item in etichette_processate]
                                    counter = 1
                                    while final_name in existing_names:
                                        final_name = f"{nome_annuncio}_{timestamp}_{counter}.png"
                                        counter += 1
                                    
                                    etichette_processate.append((processed_img, final_name))
                                    print(f"   ✅ SALVATA: {final_name} → Tot: {len(etichette_processate)}")
                                    print(f"   📊 Dimensione salvata: {len(processed_img)} bytes")
                                    debug_log.append(f"Email {email_processate}: SALVATA - {final_name} ({len(processed_img)} bytes)")
                                    pdf_trovato = True
                                    # Continua a processare altri PDF nella stessa email
                                else:
                                    print(f"   ❌ COMPLETAMENTE FALLITO: {filename} - PDF corrotto o vuoto")
                                    debug_log.append(f"Email {email_processate}: FALLIMENTO TOTALE - {filename}")
                            except Exception as e:
                                print(f"   ❌ ERRORE: {filename} - {e}")
                                continue
                    
                    if not pdf_trovato:
                        print(f"   ⚠️ NESSUN PDF VALIDO trovato in questa email")
                        debug_log.append(f"Email {email_processate}: NESSUN PDF valido")

        # Stampa debug completo nei log del server
        print(f"\n{'='*50}")
        print(f"🔍 DEBUG COMPLETO PROCESSAMENTO ETICHETTE")
        print(f"{'='*50}")
        for line in debug_log:
            print(line)
        print(f"\n=== RISULTATO FINALE ===")
        print(f"Email analizzate: {len(email_ids)}")
        print(f"Etichette salvate nel ZIP: {len(etichette_processate)}")
        for i, (_, nome) in enumerate(etichette_processate, 1):
            print(f"  {i}. {nome}")
        print(f"{'='*50}")
        
        print(f"Processate {len(etichette_processate)} etichette")
        mail.logout()

        if not etichette_processate:
            return None, []

        # Crea ZIP
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for i, (img_data, filename) in enumerate(etichette_processate, 1):
                zip_file.writestr(filename, img_data)
                print(f"📦 Aggiunto al ZIP #{i}: {filename} ({len(img_data)} bytes)")
        
        filenames_finali = [item[1] for item in etichette_processate]
        print(f"🎉 ZIP FINALE CREATO con {len(filenames_finali)} file:")
        for i, nome in enumerate(filenames_finali, 1):
            print(f"  {i}. {nome}")
        
        zip_buffer.seek(0)
        return zip_buffer.getvalue(), filenames_finali

    except Exception as e:
        print(f"Errore: {str(e)}")
        return None, []

# FUNZIONE UNIFICATA: Usa stessa logica di scarica_etichette_zip
def verifica_etichette(email_utente, password_app, giorni_da_cercare):
    try:
        IMAP_SERVER = "imap.gmail.com"
        data_inizio = datetime.now() - timedelta(days=giorni_da_cercare)
        # Formato data IMAP con mesi in inglese
        mesi_en = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        data_inizio_str = f"{data_inizio.day:02d}-{mesi_en[data_inizio.month-1]}-{data_inizio.year}"

        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(email_utente, password_app)
        mail.select("inbox")

        # Cerca con tutti i formati di mittente Vinted (con e senza trattino)
        all_email_ids = []
        search_queries = [
            f'(FROM "noreply@vinted.it" SENTSINCE {data_inizio_str})',
            f'(FROM "no-reply@vinted.it" SENTSINCE {data_inizio_str})',
            f'(FROM "noreply@vinted.com" SENTSINCE {data_inizio_str})',
            f'(FROM "no-reply@vinted.com" SENTSINCE {data_inizio_str})',
        ]
        
        for query in search_queries:
            try:
                status, messages = mail.search(None, query)
                if messages[0]:
                    all_email_ids.extend(messages[0].split())
            except:
                pass
        
        # Rimuovi duplicati mantenendo ordine originale
        seen = set()
        email_ids = []
        for eid in all_email_ids:
            if eid not in seen:
                seen.add(eid)
                email_ids.append(eid)
        # Ordina per ID decrescente (più recenti prima) e limita
        email_ids = sorted(email_ids, key=lambda x: int(x), reverse=True)[:100]

        etichette_trovate = []

        for email_id in reversed(email_ids):
            res, msg = mail.fetch(email_id, "(RFC822)")
            for response in msg:
                if isinstance(response, tuple):
                    msg = email.message_from_bytes(response[1])
                    subject = decode_header(msg["Subject"])[0][0]
                    if isinstance(subject, bytes):
                        subject = subject.decode()

                    if "etichetta digitale" in subject.lower():
                        continue

                    for part in msg.walk():
                        filename = part.get_filename()
                        if part.get_content_maintype() == 'application' and filename and filename.endswith('.pdf'):
                            if "etichetta digitale" in filename.lower() or "etichetta-digitale" in filename.lower():
                                continue
                            
                            nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-")
                            nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
                            nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
                            nome_annuncio = " ".join(nome_annuncio.split())
                            
                            etichette_trovate.append({
                                'product_name': nome_annuncio,
                                'filename': filename,
                                'subject': subject
                            })
                            break

        mail.logout()
        return etichette_trovate

    except Exception as e:
        print(f"Errore: {str(e)}")
        return []