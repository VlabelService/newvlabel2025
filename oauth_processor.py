#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import base64
import email
import fitz  # PyMuPDF
from PIL import Image, ImageDraw, ImageFont
import io
import zipfile
from datetime import datetime, timedelta
import re
from gmail_oauth import GmailOAuthClient

class VintedOAuthProcessor:
    """Processore etichette Vinted usando OAuth Gmail"""
    
    def __init__(self):
        self.gmail_client = GmailOAuthClient()
        
    def verifica_etichette_oauth(self, token_data, days=7):
        """Verifica etichette disponibili usando OAuth"""
        try:
            # Carica credenziali e costruisci servizio
            if not self.gmail_client.load_credentials_from_session(token_data):
                print("Errore caricamento credenziali OAuth")
                return []
            
            if not self.gmail_client.build_service():
                print("Errore costruzione servizio Gmail")
                return []
            
            # Calcola data di ricerca
            data_limite = datetime.now() - timedelta(days=days)
            data_ricerca = data_limite.strftime('%Y/%m/%d')
            
            # Query semplificata - prima cerca TUTTE le email Vinted
            base_query = f'from:vinted has:attachment after:{data_ricerca}'
            
            # Query completa come fallback
            detailed_query = f'from:noreply@vinted.it OR from:noreply@vinted.com OR from:noreply@vinted.fr subject:"etichetta" OR subject:"shipping" OR subject:"spedizione" has:attachment filename:pdf after:{data_ricerca}'
            
            # Usa query semplice per iniziare
            query = base_query
            
            # Cerca messaggi
            print(f"=== OAUTH EMAIL SEARCH DEBUG START ===")
            print(f"1. Data ricerca: {data_ricerca}")
            print(f"2. Query iniziale: {query}")
            print(f"3. Gmail client configurato: {self.gmail_client is not None}")
            print(f"4. Gmail service attivo: {self.gmail_client.service is not None if self.gmail_client else False}")
            
            messages = self.gmail_client.search_messages(query, max_results=50)
            print(f"5. Messaggi trovati con query iniziale: {len(messages)}")
            
            # Test progressivi per debugging
            if not messages:
                print("6. Nessun messaggio trovato - test query progressive...")
                
                # Test 1: Solo from:vinted senza data
                test1_query = 'from:vinted'
                test1_messages = self.gmail_client.search_messages(test1_query, max_results=10)
                print(f"   Test 1 - '{test1_query}': {len(test1_messages)} messaggi")
                
                # Test 2: Tutti i messaggi recenti  
                test2_query = f'after:{data_ricerca}'
                test2_messages = self.gmail_client.search_messages(test2_query, max_results=10)
                print(f"   Test 2 - '{test2_query}': {len(test2_messages)} messaggi")
                
                # Test 3: Solo has:attachment
                test3_query = 'has:attachment'
                test3_messages = self.gmail_client.search_messages(test3_query, max_results=10)
                print(f"   Test 3 - '{test3_query}': {len(test3_messages)} messaggi")
                
                # Usa i messaggi del test più ampio che ha trovato qualcosa
                if test1_messages:
                    messages = test1_messages
                    print(f"7. Usando messaggi da test 1: {len(messages)}")
                elif test2_messages:
                    messages = test2_messages  
                    print(f"7. Usando messaggi da test 2: {len(messages)}")
                elif test3_messages:
                    messages = test3_messages
                    print(f"7. Usando messaggi da test 3: {len(messages)}")
            
            print(f"8. Messaggi finali da processare: {len(messages)}")
            print("=== OAUTH EMAIL SEARCH DEBUG END ===")
            
            etichette = []
            for message in messages:
                try:
                    msg_data = self.gmail_client.get_message(message['id'])
                    if msg_data:
                        etichetta = self._processa_messaggio_oauth(msg_data)
                        if etichetta:
                            etichette.append(etichetta)
                except Exception as e:
                    print(f"Errore processamento messaggio {message['id']}: {e}")
                    import traceback
                    traceback.print_exc()
                    continue
            
            print(f"Trovate {len(etichette)} etichette con OAuth")
            return etichette
            
        except Exception as e:
            print(f"Errore verifica etichette OAuth: {e}")
            return []
    
    def _processa_messaggio_oauth(self, msg_data):
        """Processa un singolo messaggio Gmail per estrarre etichetta"""
        try:
            # Estrai oggetto per nome prodotto
            headers = msg_data.get('payload', {}).get('headers', [])
            subject = ""
            for header in headers:
                if header['name'].lower() == 'subject':
                    subject = header['value']
                    break
            
            # Cerca allegati PDF
            payload = msg_data.get('payload', {})
            pdf_data = self._estrai_pdf_da_payload(payload, msg_data)
            
            if pdf_data:
                # Estrai nome prodotto dall'oggetto
                product_name = self._estrai_nome_prodotto(subject)
                
                return {
                    'product_name': product_name,
                    'pdf_data': pdf_data,
                    'filename': f"{product_name}.png",
                    'message_id': msg_data['id']
                }
            
            return None
            
        except Exception as e:
            print(f"Errore processamento messaggio OAuth: {e}")
            return None
    
    def _estrai_pdf_da_payload(self, payload, msg_data=None):
        """Estrae dati PDF da payload Gmail"""
        try:
            # Controlla se ci sono parti multiple
            if 'parts' in payload:
                for part in payload['parts']:
                    # Ricorsione per parti annidate
                    if 'parts' in part:
                        pdf_data = self._estrai_pdf_da_payload(part, msg_data)
                        if pdf_data:
                            return pdf_data
                    
                    # Controlla se è un allegato PDF
                    if (part.get('filename', '').lower().endswith('.pdf') and 
                        part.get('body', {}).get('attachmentId')):
                        
                        attachment_id = part['body']['attachmentId']
                        # Scarica l'allegato effettivo
                        attachment_data = self.gmail_client.get_attachment(attachment_id, msg_data.get('id', '') if msg_data else '')
                        if attachment_data:
                            return attachment_data
            
            # Controlla il body principale
            body = payload.get('body', {})
            if body.get('data'):
                # Decodifica base64
                data = base64.urlsafe_b64decode(body['data'])
                if data.startswith(b'%PDF'):
                    return data
            
            return None
            
        except Exception as e:
            print(f"Errore estrazione PDF: {e}")
            return None
    
    def _estrai_nome_prodotto(self, subject):
        """Estrae nome prodotto - COPIA ESATTA di vlabel_simple.py linea 219"""
        try:
            # IDENTICA LOGICA DI vlabel_simple.py - NON MODIFICARE
            nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-")
            nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
            nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
            nome_annuncio = " ".join(nome_annuncio.split())
            
            return nome_annuncio if nome_annuncio.strip() else f"EtichettaSenzaNome{datetime.now().strftime('%H%M%S')}"
            
        except Exception as e:
            print(f"Errore estrazione nome prodotto: {e}")
            return f"EtichettaSenzaNome{datetime.now().strftime('%H%M%S')}"
    
    def scarica_etichette_oauth_zip(self, token_data, days=7):
        """Scarica etichette come ZIP usando OAuth - SMART SOLUTION"""
        try:
            # Prima verifica le etichette
            etichette = self.verifica_etichette_oauth(token_data, days)
            
            if not etichette:
                return None, []
            
            print(f"🔥 SMART ZIP: Processando {len(etichette)} etichette con metodo singolo che funziona")
            
            # Crea ZIP in memoria
            zip_buffer = io.BytesIO()
            filenames = []
            
            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                for idx, etichetta in enumerate(etichette):
                    try:
                        # USA IL METODO SINGOLO CHE FUNZIONA SEMPRE
                        processed_img = self.processa_singola_etichetta(etichetta)
                        
                        if processed_img:
                            filename = f"{etichetta['product_name']}.png"
                            filenames.append(filename)
                            zip_file.writestr(filename, processed_img)
                            print(f"✓ SMART ZIP etichetta {idx+1}/{len(etichette)}: {filename}")
                        else:
                            print(f"✗ SMART ZIP fallita {idx+1}: {etichetta['filename']}")
                        
                    except Exception as e:
                        print(f"✗ SMART ZIP errore {idx+1}: {e}")
                        # NON fare continue - prova comunque le altre
            
            print(f"🎉 SMART ZIP completato: {len(filenames)}/{len(etichette)} etichette")
            zip_buffer.seek(0)
            return zip_buffer.getvalue(), filenames
            
        except Exception as e:
            print(f"Errore SMART ZIP: {e}")
            return None, []
    
    def processa_singola_etichetta(self, etichetta):
        """Processa una singola etichetta e restituisce PNG"""
        try:
            import vlabel_simple
            processed_img = vlabel_simple.salva_etichetta(
                etichetta['pdf_data'], 
                etichetta['product_name'], 
                etichetta['filename']
            )
            return processed_img
        except Exception as e:
            print(f"Errore processamento singola etichetta: {e}")
            return None