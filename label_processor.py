import os
import logging
import imaplib
import email
from email.header import decode_header
import tempfile
import zipfile
import io
from datetime import datetime, timedelta
import fitz
from PIL import Image, ImageDraw, ImageFont

logging.basicConfig(level=logging.DEBUG)

class VintedLabelProcessor:
    def __init__(self, email_utente=None, password_app=None):
        self.IMAP_SERVER = "imap.gmail.com"
        self.email_utente = email_utente
        self.password_app = password_app
        self.mail = None
    
    def connect_gmail(self, email_utente, password_app):
        """Test di connessione Gmail"""
        try:
            self.mail = imaplib.IMAP4_SSL(self.IMAP_SERVER)
            self.mail.login(email_utente, password_app)
            return True
        except Exception as e:
            return False
    
    def disconnect_gmail(self):
        """Disconnette da Gmail"""
        if self.mail:
            try:
                self.mail.logout()
            except:
                pass
            self.mail = None
        
    def crea_etichetta_digitale(self, nome_annuncio):
        """Crea etichetta 4x6 per etichette digitali"""
        # Dimensioni etichetta 4x6 pollici in pixel (300 DPI)
        width, height = 1200, 1800  # 4x6 inches at 300 DPI
        
        # Crea immagine bianca
        img = Image.new('RGB', (width, height), 'white')
        draw = ImageDraw.Draw(img)
        
        # Lista di font da provare
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 
            "/System/Library/Fonts/Helvetica.ttc",
            "/System/Library/Fonts/Arial.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf"
        ]
        
        # Trova font disponibile
        font_main = None
        font_small = None
        for path in font_paths:
            try:
                font_main = ImageFont.truetype(path, 100)
                font_small = ImageFont.truetype(path, 60)
                break
            except:
                continue
        
        if font_main is None:
            font_main = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Testo principale "ETICHETTA DIGITALE"
        text_main = "ETICHETTA DIGITALE"
        bbox_main = font_main.getbbox(text_main)
        w_main = bbox_main[2] - bbox_main[0]
        h_main = bbox_main[3] - bbox_main[1]
        x_main = (width - w_main) // 2
        y_main = height // 3
        
        draw.text((x_main, y_main), text_main, fill="red", font=font_main)
        
        # Nome dell'annuncio sotto
        if len(nome_annuncio) > 30:
            # Dividi in due righe se troppo lungo
            words = nome_annuncio.split()
            mid = len(words) // 2
            line1 = " ".join(words[:mid])
            line2 = " ".join(words[mid:])
            
            bbox1 = font_small.getbbox(line1)
            bbox2 = font_small.getbbox(line2)
            w1, h1 = bbox1[2] - bbox1[0], bbox1[3] - bbox1[1]
            w2, h2 = bbox2[2] - bbox2[0], bbox2[3] - bbox2[1]
            
            x1 = (width - w1) // 2
            x2 = (width - w2) // 2
            y1 = y_main + h_main + 100
            y2 = y1 + h1 + 20
            
            draw.text((x1, y1), line1, fill="black", font=font_small)
            draw.text((x2, y2), line2, fill="black", font=font_small)
        else:
            bbox_small = font_small.getbbox(nome_annuncio)
            w_small = bbox_small[2] - bbox_small[0]
            h_small = bbox_small[3] - bbox_small[1]
            x_small = (width - w_small) // 2
            y_small = y_main + h_main + 100
            
            draw.text((x_small, y_small), nome_annuncio, fill="black", font=font_small)
        
        # Converti in bytes
        img_buffer = io.BytesIO()
        img.save(img_buffer, format='PNG')
        img_buffer.seek(0)
        return img_buffer.getvalue()

    def aggiungi_titolo(self, img, testo, testo_pdf=""):
        """Funzione originale dal tuo script"""
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 65)
        except:
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 65)
            except:
                font = ImageFont.load_default()
        bbox = font.getbbox(testo)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        x = (img.width - w) // 2

        # Se è DHL PARCEL CONNECT, posiziona a metà altezza
        if "dhl parcel connect" in testo_pdf.lower():
            y = (img.height - h) // 2
        else:
            y = img.height - h - 30

        draw.text((x, y), testo, fill="black", font=font)
        return img

    def scegli_crop(self, testo, filename):
        """Funzione originale dal tuo script"""
        testo = testo.replace("\n", " ").replace("\r", " ").strip().lower()
        filename = filename.lower()

        if "inpost" in testo and "codice qr" in testo:
            return None, None, False
        elif "un po' di nastro adesivo sarà sufficiente" in testo:
            return [50, 500, 550, 900], "rotate", False
        elif "scheda destinatario da inserire all'interno del pacco" in testo:
            return [0, 0, 1200, 400], None, True
        elif "rif" in testo and "inpost" not in testo:
            return [0, 0, 350, 450], None, False
        elif "poste" in testo or "poste" in filename:
            return [0, 0, 430, 430], None, False
        elif not testo.strip():  # Caso UPS: nessun testo rilevato
            return [0, 0, 300, 400], None, False
        else:
            return None, None, False

    def centra_canvas(self, img, crop_rect, usa_speciale, canvas_w=1200, canvas_h=1800):
        """Funzione originale dal tuo script"""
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
            canvas.paste(img, (offset_x, offset_y))
            return canvas

    def salva_etichetta(self, raw_pdf, nome_annuncio, filename):
        """Funzione originale dal tuo script, modificata per restituire bytes invece di salvare file"""
        doc = fitz.open(stream=raw_pdf, filetype="pdf")
        page = doc[0]
        testo = page.get_text().replace('\n', ' ').replace('\r', ' ').strip().lower()
        crop_rect, rotazione, usa_speciale = self.scegli_crop(testo, filename)

        if crop_rect:
            try:
                pix = page.get_pixmap(clip=fitz.Rect(*crop_rect), dpi=300)
            except Exception as e:
                print(f"Errore crop: {e}")
                pix = page.get_pixmap(dpi=300)
        else:
            pix = page.get_pixmap(dpi=300)

        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")

        if rotazione == "rotate":
            img = img.rotate(90, expand=True)
        if crop_rect == [0, 0, 1200, 400]:
            img = img.rotate(90, expand=True)

        img = self.centra_canvas(img, crop_rect, usa_speciale)
        img = self.aggiungi_titolo(img, nome_annuncio, testo)

        # Salva in buffer invece che su file
        img_buffer = io.BytesIO()
        img.save(img_buffer, format='PNG')
        doc.close()
        return img_buffer.getvalue()

    def check_available_labels(self, email_utente, password_app, giorni_da_cercare):
        """Verifica etichette disponibili - logica originale dal tuo script"""
        try:
            data_inizio = datetime.now() - timedelta(days=giorni_da_cercare)
            # Formato data IMAP con mesi in inglese
            mesi_en = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
            data_inizio_str = f"{data_inizio.day:02d}-{mesi_en[data_inizio.month-1]}-{data_inizio.year}"

            mail = imaplib.IMAP4_SSL(self.IMAP_SERVER)
            mail.login(email_utente, password_app)
            mail.select("inbox")

            # Cerca email Vinted per oggetto e mittente
            all_email_ids = []
            
            print(f"=== INIZIO RICERCA EMAIL ===", flush=True)
            print(f"Data ricerca: {data_inizio_str}", flush=True)
            
            # Cerca con tutti i formati possibili (con e senza trattino)
            search_queries = [
                'FROM "noreply@vinted.it"',
                'FROM "no-reply@vinted.it"',
                'FROM "noreply@vinted.com"',
                'FROM "no-reply@vinted.com"',
                'FROM "vinted"',
                'SUBJECT "etichetta"',
            ]
            
            for query in search_queries:
                try:
                    print(f"Eseguo query: {query}")
                    status, messages = mail.search(None, query)
                    print(f"Status: {status}, Messages: {messages}")
                    if messages[0]:
                        found_ids = messages[0].split()
                        all_email_ids.extend(found_ids)
                        print(f"Query '{query}': trovate {len(found_ids)} email")
                    else:
                        print(f"Query '{query}': nessuna email trovata")
                except Exception as e:
                    print(f"Errore query '{query}': {e}")
            
            # Rimuovi duplicati
            email_ids = list(set(all_email_ids))
            logging.info(f"Ricerca email Vinted dal {data_inizio_str}: trovate {len(email_ids)} email totali")

            labels_found = []
            processed_count = 0

            for email_id in reversed(email_ids):
                if processed_count >= 50:  # Limite più alto per trovare più etichette
                    break
                res, msg = mail.fetch(email_id, "(RFC822)")
                processed_count += 1
                for response in msg:
                    if isinstance(response, tuple):
                        msg = email.message_from_bytes(response[1])
                        subject = decode_header(msg["Subject"])[0][0]
                        if isinstance(subject, bytes):
                            subject = subject.decode()

                        logging.info(f"Processando email: {subject}")

                        # Gestisce etichette digitali
                        is_digital_label = "etichetta digitale" in subject.lower()
                        
                        if is_digital_label:
                            try:
                                nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-")
                                nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
                                nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
                                nome_annuncio = " ".join(nome_annuncio.split())
                            except:
                                nome_annuncio = "EtichettaDigitale" + datetime.now().strftime("%H%M%S")
                            
                            labels_found.append({
                                'product_name': nome_annuncio,
                                'filename': f'{nome_annuncio}_digitale.png',
                                'subject': subject,
                                'is_digital': True
                            })
                            logging.info(f"Etichetta digitale trovata: {nome_annuncio}")
                            continue

                        try:
                            nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-")
                            nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
                            nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
                            nome_annuncio = " ".join(nome_annuncio.split())
                        except:
                            nome_annuncio = "EtichettaSenzaNome" + datetime.now().strftime("%H%M%S")

                        pdf_found = False
                        for part in msg.walk():
                            filename = part.get_filename()
                            if part.get_content_maintype() == 'application' and filename and filename.endswith('.pdf'):
                                if "etichetta digitale" in filename.lower() or "etichetta-digitale" in filename.lower():
                                    print(f"Salto file: {filename}")
                                    continue
                                pdf_found = True
                                labels_found.append({
                                    'product_name': nome_annuncio,
                                    'filename': filename,
                                    'subject': subject
                                })
                                logging.info(f"Etichetta trovata: {nome_annuncio} - {filename}")
                                break

                        if not pdf_found:
                            logging.info(f"Nessun PDF trovato in: {subject}")

            mail.logout()
            return {
                'success': True,
                'count': len(labels_found),
                'labels': labels_found
            }

        except Exception as e:
            logging.error(f"Errore: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'count': 0,
                'labels': []
            }

    def download_and_process_labels(self, email_utente, password_app, giorni_da_cercare):
        """Scarica e processa etichette - logica originale dal tuo script"""
        try:
            data_inizio = datetime.now() - timedelta(days=giorni_da_cercare)
            # Formato data IMAP con mesi in inglese
            mesi_en = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
            data_inizio_str = f"{data_inizio.day:02d}-{mesi_en[data_inizio.month-1]}-{data_inizio.year}"

            mail = imaplib.IMAP4_SSL(self.IMAP_SERVER)
            mail.login(email_utente, password_app)
            mail.select("inbox")

            # Cerca email Vinted per oggetto (più affidabile del mittente)
            all_email_ids = []
            
            search_queries = [
                'FROM "noreply@vinted.it"',
                'FROM "no-reply@vinted.it"',
                'FROM "noreply@vinted.com"',
                'FROM "no-reply@vinted.com"',
                'FROM "vinted"',
                'SUBJECT "etichetta"',
            ]
            
            for query in search_queries:
                try:
                    status, messages = mail.search(None, query)
                    if messages[0]:
                        all_email_ids.extend(messages[0].split())
                except:
                    pass
            
            # Rimuovi duplicati
            email_ids = list(set(all_email_ids))

            labels_data = []
            processed_count = 0

            for email_id in reversed(email_ids):
                if processed_count >= 50:  # Limite più alto per trovare più etichette
                    break
                res, msg = mail.fetch(email_id, "(RFC822)")
                processed_count += 1
                for response in msg:
                    if isinstance(response, tuple):
                        msg = email.message_from_bytes(response[1])
                        subject = decode_header(msg["Subject"])[0][0]
                        if isinstance(subject, bytes):
                            subject = subject.decode()

                        # Gestisce etichette digitali nel download
                        is_digital_label = "etichetta digitale" in subject.lower()
                        
                        if is_digital_label:
                            try:
                                nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-")
                                nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
                                nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
                                nome_annuncio = " ".join(nome_annuncio.split())
                            except:
                                nome_annuncio = "EtichettaDigitale" + datetime.now().strftime("%H%M%S")
                            
                            # Crea etichetta digitale personalizzata
                            digital_img = self.crea_etichetta_digitale(nome_annuncio)
                            
                            # Crea nome file unico
                            base_name = f"{nome_annuncio}_digitale.png"
                            counter = 1
                            final_name = base_name
                            existing_names = [item[1] for item in labels_data]
                            while final_name in existing_names:
                                final_name = f"{nome_annuncio}_digitale_{counter}.png"
                                counter += 1
                            
                            labels_data.append((digital_img, final_name))
                            logging.info(f"Etichetta digitale creata: {final_name}")
                            continue

                        try:
                            nome_annuncio = subject.split(" etichetta")[0].strip().replace('"', '').replace("/", "-") 
                            nome_annuncio = nome_annuncio.replace("T-Shirt", "").replace("t-shirt", "").replace("T-shirt", "")
                            nome_annuncio = nome_annuncio.replace("NUOVA", "").replace("Nuova", "").replace("nuova", "")
                            nome_annuncio = " ".join(nome_annuncio.split())
                        except:
                            nome_annuncio = "EtichettaSenzaNome" + datetime.now().strftime("%H%M%S")

                        for part in msg.walk():
                            filename = part.get_filename()
                            if part.get_content_maintype() == 'application' and filename and filename.endswith('.pdf'):
                                if "etichetta digitale" in filename.lower() or "etichetta-digitale" in filename.lower():
                                    continue
                                raw_pdf = part.get_payload(decode=True)
                                processed_img = self.salva_etichetta(raw_pdf, nome_annuncio, filename)
                                
                                # Crea nome file unico
                                base_name = f"{nome_annuncio}.png"
                                counter = 1
                                final_name = base_name
                                existing_names = [item[1] for item in labels_data]
                                while final_name in existing_names:
                                    final_name = f"{nome_annuncio}_{counter}.png"
                                    counter += 1
                                
                                labels_data.append((processed_img, final_name))

            mail.logout()

            if not labels_data:
                return None

            # Crea ZIP
            zip_buffer = io.BytesIO()
            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                for img_data, filename in labels_data:
                    zip_file.writestr(filename, img_data)

            zip_buffer.seek(0)
            return zip_buffer.getvalue()

        except Exception as e:
            logging.error(f"Errore: {str(e)}")
            return None
    
    def find_shipping_labels(self, giorni_da_cercare):
        """Alias per compatibilità con app.py - serve per /check-labels"""
        return self.check_available_labels(self.email_utente, self.password_app, giorni_da_cercare)
    
    def process_labels_to_zip(self, giorni_da_cercare):
        """Alias per compatibilità con app.py - serve per /process-labels"""
        return self.download_and_process_labels(self.email_utente, self.password_app, giorni_da_cercare)