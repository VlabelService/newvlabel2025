#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Sistema di traduzioni per VLabel
TRANSLATIONS = {
    'it': {
        # Landing page
        'brand_subtitle': 'Scarica etichette Vinted in modo automatizzato',
        'password_placeholder': 'Inserisci la password',
        'login_button': 'Accedi',
        'wrong_password': 'Password non corretta',
        
        # Dashboard
        'dashboard': 'Dashboard',
        'privacy_policy': 'Privacy Policy',
        'main_title': 'VLabel',
        'main_subtitle': 'Scarica e formatta automaticamente le tue etichette Vinted',
        'email_label': 'Email Gmail',
        'email_placeholder': 'tua-email@gmail.com',
        'password_label': 'Password App Gmail',
        'password_help': 'Usa una password specifica per le app, non la tua password Gmail normale',
        'days_label': 'Giorni da cercare',
        'days_help': 'Numero di giorni indietro per cercare le email (max 30)',
        'title_label': 'Titolo personalizzato (opzionale)',
        'title_placeholder': 'Es: SPEDIZIONE VINTED',
        'title_help': 'Aggiunge un titolo sopra ogni etichetta',
        'process_button': 'Elabora Etichette',
        'processing': 'Elaborazione in corso...',
        'download_button': 'Scarica ZIP',
        'how_it_works': 'Come Funziona',
        'requirements': 'Requisiti',
        'how_to_use': 'Come Usare',
        
        # Dashboard specific
        'dashboard_title': 'VLabel Dashboard',
        'logout': 'Logout',
        'access_data': 'Dati di Accesso',
        'email_field_label': 'Email',
        'email_help_text': 'Usa la tua email che utilizzi per Vinted',
        'password_field_label': 'Password',
        'password_help_text': 'Usa una password temporanea Gmail specifica per questo servizio per mantenere al sicuro la tua password principale - ',
        'temp_password_link': 'Come generare una password temporanea',
        'verify_before_email': 'Inserisci email e password prima di verificare',
        
        # Sezione Sicurezza Gmail
        'security_privacy_title': 'Importante – Sicurezza e Privacy Gmail',
        'security_access_description': 'Per funzionare, questo servizio richiede l\'accesso alle email con le etichette di spedizione Vinted.',
        'security_no_main_password': 'Non ti verrà mai chiesta la tua password principale di Google.',
        'security_app_password_desc': 'Ti verrà chiesto di generare una Password per App temporanea, una funzione ufficiale di Google.',
        'security_safe': 'È sicura – È una password dedicata solo a questa applicazione',
        'security_temporary': 'È temporanea – Puoi revocarla in qualsiasi momento dal tuo account Google',
        'security_isolated': 'È isolata – Non dà accesso completo alla tua casella email, solo alle etichette',
        'security_revoke_info': 'Una volta cancellata la password per app, nessuno potrà più accedere alle tue etichette Vinted.',
        
        # Guida Password
        'generate_temp_password': 'Come Generare una Password Temporanea Gmail',
        'what_is_app_password': 'Cos\'è una Password per App?',
        'app_password_description': 'È una password temporanea che Google genera specificatamente per questa applicazione. Non è la tua password normale di Gmail.',
        'steps': 'Passaggi:',
        'step1': 'Vai alle Impostazioni Password per App di Google',
        'step2': 'Accedi al tuo account Google se richiesto',
        'step3': 'Scrivi "VLabel" come nome dell\'app',
        'step4': 'Clicca "Genera"',
        'step5': 'Copia la password di 16 caratteri generata',
        'step6': 'Incolla questa password nel campo sopra',
        'advantages': 'Vantaggi:',
        'advantage_security': 'Sicurezza: La tua password principale resta segreta',
        'advantage_control': 'Controllo: Puoi revocarla in qualsiasi momento',
        'advantage_specific': 'Specifico: Funziona solo per questa app',
        'google_app_passwords_link': 'Vai a Google Password per App',
        
        # Footer
        'vlabel_2025': 'VLabel 2025',
        'not_affiliated_vinted': 'Questo servizio non è affiliato, approvato, sponsorizzato né supportato da Vinted.',
        'trademarks_disclaimer': 'Tutti i marchi, loghi e nomi appartengono ai rispettivi proprietari.',
        'labels_found': 'Etichette Trovate',
        'processing_in_progress': 'Elaborazione in Corso',
        'download_preparation': 'Preparazione download...',
        'gmail_requirements': 'L\'indirizzo Gmail collegato al tuo account Vinted',
        'at_least_one_label': 'Per funzionare, è necessario che le etichette siano già state generate su Vinted',
        'insert_gmail_credentials': 'Connetti con password per app',
        'select_days_range': 'Seleziona l\'intervallo di giorni',
        'verify_available_labels': 'Verifica le etichette disponibili',
        'download_formatted_zip': 'Scarica il ZIP con le etichette formattate',
        'one_day': '1 giorno',
        'five_days': '5 giorni',
        
        # OAuth
        'oauth_signin': 'Accedi con Google',
        'oauth_connected': 'Gmail Connesso',
        'oauth_disconnect': 'Disconnetti Gmail',
        'account_section': 'Account',
        'processing_section': 'Elaborazione Etichette',
        
        # Features
        'features_title': 'Funzionalità',
        'feature1_title': 'Recupera automaticamente le email da Vinted',
        'feature1_desc': 'Preleva solo le email con le etichette di spedizione.',
        'feature2_title': 'Riconosce automaticamente il corriere',
        'feature2_desc': 'Supporta Poste Italiane, InPost, DHL, UPS e altri.',
        'feature3_title': 'Ritaglia l\'etichetta nel formato corretto',
        'feature3_desc': 'Niente margini inutili, pronta da stampare in 4x6 sulle stampanti termiche adesive più comuni.',
        'feature4_title': 'Aggiunge il nome dell\'annuncio',
        'feature4_desc': 'Perfetto per scrivere a mano o organizzare i pacchi.',
        'feature5_title': 'Scarica tutte le etichette in un file ZIP',
        'feature5_desc': 'Un click e hai tutto, pronto da stampare.',
        
        # Messages
        'success_message': 'Etichette elaborate con successo!',
        'error_message': 'Errore durante l\'elaborazione',
        'no_labels_found': 'Nessuna etichetta trovata nel periodo specificato',
        'enter_email_password': 'Inserisci email e password prima di verificare',
        'no_labels_found_period': 'Nessuna etichetta trovata nel periodo selezionato',
        'found_labels_ready': 'Trovate {count} etichette pronte per il download!',
        'error_verifying_labels': 'Errore durante la verifica delle etichette',
        'connection_error_retry': 'Errore di connessione. Riprova più tardi.',
        'oauth_disconnect_confirm': 'Sei sicuro di voler disconnettere Gmail?',
        'download_completed': 'Download completato! Controlla la cartella Download.',
        'no_labels_found_display': 'Nessuna etichetta trovata',
        'download_single': 'Download',
        
        # Connection status messages
        'connection_success': 'Connessione Gmail riuscita!',
        'connection_ready_message': 'Account connesso correttamente. Ora puoi cercare le etichette.',
        'connecting_gmail': 'Connessione a Gmail in corso...',
        'connection_failed': 'Connessione Gmail fallita. Verifica email e password.',
        
        # Access data section
        'access_data': 'Dati di Accesso',
        'email': 'Email',
        'verify_credentials': 'Verifica Credenziali',
        'credentials_verified': 'Connesso',
        'credentials_verified_success': 'Credenziali Gmail verificate correttamente! Ora puoi elaborare le etichette.',
        'enter_credentials_verify': 'Inserisci email e password per la verifica',
        'invalid_credentials': 'Credenziali non valide. Verifica email e password.',
        'connection_error': 'Errore di connessione. Riprova più tardi.',
        
        # Search interval section
        'search_interval': 'Intervallo di ricerca',
        'search_explanation': 'Indica quanti giorni indietro il tool deve controllare nella tua casella Gmail per trovare le etichette di spedizione Vinted.',
        'useful_tip': 'Suggerimento utile:',
        'tip_description': 'Genera tutte le etichette su Vinted quando sei davvero pronto a spedire. In questo modo ti basta cercare "1 giorno indietro".',
        'days_selected': 'giorni selezionati',
        
        # Etichette section
        'labels_section': 'Etichette',
        
        # Progress messages
        'searching_labels': 'Ricerca etichette...',
        'processing_images': 'Elaborazione immagini...',
        'preparing_download': 'Preparazione download...',
        'almost_ready': 'Quasi pronto...',
        'label_ready': 'Pronta',
        
        # Landing page footer & legal
        'access_password_label': 'Password di Accesso',
        'terms_service': 'Termini di Servizio',
        'privacy_policy_link': 'Privacy Policy',
        'not_affiliated': 'Non siamo affiliati né certificati da Vinted'
    },
    
    'en': {
        # Landing page
        'brand_subtitle': 'Download Vinted labels automatically',
        'password_placeholder': 'Enter password',
        'login_button': 'Login',
        'wrong_password': 'Incorrect password',
        
        # Dashboard
        'dashboard': 'Dashboard',
        'privacy_policy': 'Privacy Policy',
        'main_title': 'VLabel',
        'main_subtitle': 'Download and format your Vinted labels automatically',
        'email_label': 'Gmail Email',
        'email_placeholder': 'your-email@gmail.com',
        'password_label': 'Gmail App Password',
        'password_help': 'Use an app-specific password, not your regular Gmail password',
        'days_label': 'Days to search',
        'days_help': 'Number of days back to search for emails (max 30)',
        'title_label': 'Custom title (optional)',
        'title_placeholder': 'Ex: VINTED SHIPPING',
        'title_help': 'Adds a title above each label',
        'process_button': 'Process Labels',
        'processing': 'Processing...',
        'download_button': 'Download ZIP',
        'how_it_works': 'How It Works',
        'requirements': 'Requirements',
        'how_to_use': 'How to Use',
        
        # Dashboard specific
        'dashboard_title': 'VLabel Dashboard',
        'logout': 'Logout',
        'access_data': 'Access Data',
        'email_field_label': 'Email',
        'email_help_text': 'Use your email that you use for Vinted',
        'password_field_label': 'Password',
        'password_help_text': 'Use a temporary Gmail password specific to this service to keep your main password safe - ',
        'temp_password_link': 'How to generate a temporary password',
        'verify_before_email': 'Enter email and password before verifying',
        
        # Gmail Security Section
        'security_privacy_title': 'Important – Gmail Security and Privacy',
        'security_access_description': 'To function, this service requires access to emails with Vinted shipping labels.',
        'security_no_main_password': 'You will never be asked for your main Google password.',
        'security_app_password_desc': 'You will be asked to generate a temporary App Password, an official Google feature.',
        'security_safe': 'It\'s safe – It\'s a password dedicated only to this application',
        'security_temporary': 'It\'s temporary – You can revoke it anytime from your Google account',
        'security_isolated': 'It\'s isolated – It doesn\'t give full access to your mailbox, only to labels',
        'security_revoke_info': 'Once the app password is deleted, no one will be able to access your Vinted labels anymore.',
        
        # Password Guide
        'generate_temp_password': 'How to Generate a Temporary Gmail Password',
        'what_is_app_password': 'What is an App Password?',
        'app_password_description': 'It\'s a temporary password that Google generates specifically for this application. It\'s not your normal Gmail password.',
        'steps': 'Steps:',
        'step1': 'Go to Google App Password Settings',
        'step2': 'Sign in to your Google account if prompted',
        'step3': 'Write "VLabel" as the app name',
        'step4': 'Click "Generate"',
        'step5': 'Copy the generated 16-character password',
        'step6': 'Paste this password in the field above',
        'advantages': 'Advantages:',
        'advantage_security': 'Security: Your main password stays secret',
        'advantage_control': 'Control: You can revoke it anytime',
        'advantage_specific': 'Specific: Works only for this app',
        'google_app_passwords_link': 'Go to Google App Passwords',
        
        # Footer
        'vlabel_2025': 'VLabel 2025',
        'not_affiliated_vinted': 'This service is not affiliated, approved, sponsored or supported by Vinted.',
        'trademarks_disclaimer': 'All trademarks, logos and names belong to their respective owners.',
        'labels_found': 'Labels Found',
        'processing_in_progress': 'Processing in Progress',
        'download_preparation': 'Preparing download...',
        'gmail_requirements': 'The Gmail address linked to your Vinted account',
        'at_least_one_label': 'To work, labels must have already been generated on Vinted',
        'insert_gmail_credentials': 'Connect with app password',
        'select_days_range': 'Select days range',
        'verify_available_labels': 'Verify available labels',
        'download_formatted_zip': 'Download ZIP with formatted labels',
        'one_day': '1 day',
        'five_days': '5 days',
        
        # OAuth
        'oauth_signin': 'Sign in with Google',
        'oauth_connected': 'Gmail Connected',
        'oauth_disconnect': 'Disconnect Gmail',
        'account_section': 'Account',
        'processing_section': 'Label Processing',
        
        # Features
        'features_title': 'Features',
        'feature1_title': 'Automatically retrieve emails from Vinted',
        'feature1_desc': 'Fetches only emails with shipping labels.',
        'feature2_title': 'Automatically recognizes the carrier',
        'feature2_desc': 'Supports Poste Italiane, InPost, DHL, UPS and others.',
        'feature3_title': 'Crops the label to the correct format',
        'feature3_desc': 'No unnecessary margins, ready to print 4x6 on the most common thermal adhesive printers.',
        'feature4_title': 'Adds the listing name',
        'feature4_desc': 'Perfect for handwriting or organizing packages.',
        'feature5_title': 'Download all labels in a ZIP file',
        'feature5_desc': 'One click and you have everything, ready to print.',
        
        # Messages
        'success_message': 'Labels processed successfully!',
        'error_message': 'Error during processing',
        'no_labels_found': 'No labels found in the specified period',
        'enter_email_password': 'Enter email and password before verifying',
        'no_labels_found_period': 'No labels found in the selected period',
        'found_labels_ready': 'Found {count} labels ready for download!',
        'error_verifying_labels': 'Error while verifying labels',
        'connection_error_retry': 'Connection error. Try again later.',
        'oauth_disconnect_confirm': 'Are you sure you want to disconnect Gmail?',
        'download_completed': 'Download completed! Check your Downloads folder.',
        'no_labels_found_display': 'No labels found',
        'download_single': 'Download',
        
        # Connection status messages
        'connection_success': 'Gmail connection successful!',
        'connection_ready_message': 'Account connected successfully. You can now search for labels.',
        'connecting_gmail': 'Connecting to Gmail...',
        'connection_failed': 'Gmail connection failed. Check email and password.',
        
        # Access data section
        'access_data': 'Access Data',
        'email': 'Email',
        'verify_credentials': 'Verify Credentials',
        'credentials_verified': 'Connected',
        'credentials_verified_success': 'Gmail credentials verified successfully! Now you can process labels.',
        'enter_credentials_verify': 'Enter email and password for verification',
        'invalid_credentials': 'Invalid credentials. Check email and password.',
        'connection_error': 'Connection error. Please try again later.',
        
        # Search interval section
        'search_interval': 'Search Interval',
        'search_explanation': 'Indicates how many days back the tool should check in your Gmail inbox to find Vinted shipping labels.',
        'useful_tip': 'Useful tip:',
        'tip_description': 'Generate labels on Vinted when you\'re really ready to ship. This way you just need to search "1 day back".',
        'days_selected': 'days selected',
        
        # Labels section
        'labels_section': 'Labels',
        
        # Progress messages
        'searching_labels': 'Searching labels...',
        'processing_images': 'Processing images...',
        'preparing_download': 'Preparing download...',
        'almost_ready': 'Almost ready...',
        'label_ready': 'Ready',
        
        # Landing page footer & legal
        'access_password_label': 'Access Password',
        'terms_service': 'Terms of Service',
        'privacy_policy_link': 'Privacy Policy',
        'not_affiliated': 'We are not affiliated with or certified by Vinted',
        
        # App Password Guide
        'gmail_access_title': 'Gmail Access',
        'gmail_access_desc': 'Use your Gmail email and an App Password to access labels.',
        'how_to_setup': 'How to Setup',
        'app_password_guide_title': 'Gmail App Password Guide',
        'app_password_guide_subtitle': 'Learn how to create a Gmail App Password in a few simple steps',
        'important_notice': 'Important Notice',
        'not_your_login_password': 'This is NOT your normal login password! It\'s a special password generated by Google for apps.',
        'step_1_title': 'Go to Google Account Settings',
        'step_1_desc': 'Go to myaccount.google.com and click on "Security" in the sidebar.',
        'step_2_title': 'Enable Two-Step Verification',
        'step_2_desc': 'If not already enabled, you need to enable two-step verification to create app passwords.',
        'step_2_note': 'This is a Google security requirement and cannot be skipped.',
        'step_3_title': 'Create App Password',
        'step_3_desc': 'Search for "App passwords" and create a new password for "Mail". Google will generate a 16-character password.',
        'step_4_title': 'Use Password in VLabel',
        'step_4_desc': 'Copy the generated password and use it in VLabel along with your normal Gmail email.',
        'example': 'Example',
        'security_tip_1': 'The password only works for this specific app',
        'security_tip_2': 'You can revoke it anytime from Google settings',
        'security_tip_3': 'Never share it with anyone',
        'faq_title': 'Frequently Asked Questions',
        'faq_1_question': 'Why can\'t I use my normal password?',
        'faq_1_answer': 'Google requires special app passwords for third-party applications for security reasons. Your normal password won\'t work.',
        'faq_2_question': 'Is it safe to use an app password?',
        'faq_2_answer': 'Yes, app passwords are designed specifically for this purpose. They have limited access and can be revoked at any time.',
        'faq_3_question': 'What happens if I forget my app password?',
        'faq_3_answer': 'You can always generate a new app password from Google settings. The old one will automatically stop working.',
        'back_to_dashboard': 'Back to Dashboard'
    },
    
    'fr': {
        # Landing page
        'brand_subtitle': 'Téléchargez les étiquettes Vinted automatiquement',
        'password_placeholder': 'Entrez le mot de passe',
        'login_button': 'Connexion',
        'wrong_password': 'Mot de passe incorrect',
        
        # Dashboard
        'dashboard': 'Tableau de bord',
        'privacy_policy': 'Politique de confidentialité',
        'main_title': 'VLabel',
        'main_subtitle': 'Téléchargez et formatez automatiquement vos étiquettes Vinted',
        'email_label': 'Email Gmail',
        'email_placeholder': 'votre-email@gmail.com',
        'password_label': 'Mot de passe d\'app Gmail',
        'password_help': 'Utilisez un mot de passe spécifique à l\'application, pas votre mot de passe Gmail habituel',
        'days_label': 'Jours à rechercher',
        'days_help': 'Nombre de jours en arrière pour rechercher les emails (max 30)',
        'title_label': 'Titre personnalisé (optionnel)',
        'title_placeholder': 'Ex: EXPÉDITION VINTED',
        'title_help': 'Ajoute un titre au-dessus de chaque étiquette',
        'process_button': 'Traiter les étiquettes',
        'processing': 'Traitement en cours...',
        'download_button': 'Télécharger ZIP',
        'how_it_works': 'Comment ça marche',
        'requirements': 'Exigences',
        'how_to_use': 'Comment utiliser',
        
        # Dashboard specific
        'dashboard_title': 'Tableau de bord VLabel',
        'logout': 'Déconnexion',
        'access_data': 'Données d\'accès',
        'email_field_label': 'Email',
        'email_help_text': 'Utilisez votre email que vous utilisez pour Vinted',
        'password_field_label': 'Mot de passe',
        'password_help_text': 'Utilisez un mot de passe Gmail temporaire spécifique à ce service pour garder votre mot de passe principal en sécurité - ',
        'temp_password_link': 'Comment générer un mot de passe temporaire',
        'verify_before_email': 'Entrez l\'email et le mot de passe avant de vérifier',
        
        # Section Sécurité Gmail
        'security_privacy_title': 'Important – Sécurité et Confidentialité Gmail',
        'security_access_description': 'Pour fonctionner, ce service nécessite l\'accès aux emails avec les étiquettes d\'expédition Vinted.',
        'security_no_main_password': 'Votre mot de passe principal Google ne vous sera jamais demandé.',
        'security_app_password_desc': 'Il vous sera demandé de générer un mot de passe d\'application temporaire, une fonctionnalité officielle de Google.',
        'security_safe': 'C\'est sûr – C\'est un mot de passe dédié uniquement à cette application',
        'security_temporary': 'C\'est temporaire – Vous pouvez le révoquer à tout moment depuis votre compte Google',
        'security_isolated': 'C\'est isolé – Cela ne donne pas un accès complet à votre boîte mail, seulement aux étiquettes',
        'security_revoke_info': 'Une fois le mot de passe d\'application supprimé, personne ne pourra plus accéder à vos étiquettes Vinted.',
        
        # Guide Mot de Passe
        'generate_temp_password': 'Comment Générer un Mot de Passe Gmail Temporaire',
        'what_is_app_password': 'Qu\'est-ce qu\'un Mot de Passe d\'Application?',
        'app_password_description': 'C\'est un mot de passe temporaire que Google génère spécifiquement pour cette application. Ce n\'est pas votre mot de passe Gmail normal.',
        'steps': 'Étapes:',
        'step1': 'Allez aux Paramètres de Mot de Passe d\'Application de Google',
        'step2': 'Connectez-vous à votre compte Google si demandé',
        'step3': 'Écrivez "VLabel" comme nom de l\'app',
        'step4': 'Cliquez "Générer"',
        'step5': 'Copiez le mot de passe de 16 caractères généré',
        'step6': 'Collez ce mot de passe dans le champ ci-dessus',
        'advantages': 'Avantages:',
        'advantage_security': 'Sécurité: Votre mot de passe principal reste secret',
        'advantage_control': 'Contrôle: Vous pouvez le révoquer à tout moment',
        'advantage_specific': 'Spécifique: Fonctionne uniquement pour cette app',
        'google_app_passwords_link': 'Aller aux Mots de Passe d\'App Google',
        
        # Pied de page
        'vlabel_2025': 'VLabel 2025',
        'not_affiliated_vinted': 'Ce service n\'est pas affilié, approuvé, sponsorisé ni supporté par Vinted.',
        'trademarks_disclaimer': 'Toutes les marques, logos et noms appartiennent à leurs propriétaires respectifs.',
        'labels_found': 'Étiquettes trouvées',
        'processing_in_progress': 'Traitement en cours',
        'download_preparation': 'Préparation du téléchargement...',
        'gmail_requirements': 'L\'adresse Gmail liée à votre compte Vinted',
        'at_least_one_label': 'Pour fonctionner, les étiquettes doivent avoir déjà été générées sur Vinted',
        'insert_gmail_credentials': 'Se connecter avec mot de passe d\'app',
        'select_days_range': 'Sélectionnez la plage de jours',
        'verify_available_labels': 'Vérifiez les étiquettes disponibles',
        'download_formatted_zip': 'Téléchargez le ZIP avec les étiquettes formatées',
        'one_day': '1 jour',
        'five_days': '5 jours',
        
        # OAuth
        'oauth_signin': 'Se connecter avec Google',
        'oauth_connected': 'Gmail Connecté',
        'oauth_disconnect': 'Déconnecter Gmail',
        'account_section': 'Compte',
        'processing_section': 'Traitement des Étiquettes',
        
        # Features
        'features_title': 'Fonctionnalités',
        'feature1_title': 'Récupère automatiquement les emails de Vinted',
        'feature1_desc': 'Ne prélève que les emails avec les étiquettes d\'expédition.',
        'feature2_title': 'Reconnaît automatiquement le transporteur',
        'feature2_desc': 'Supporte Poste Italiane, InPost, DHL, UPS et autres.',
        'feature3_title': 'Découpe l\'étiquette au format correct',
        'feature3_desc': 'Aucune marge inutile, prête à imprimer en 4x6 sur les imprimantes thermiques adhésives les plus communes.',
        'feature4_title': 'Ajoute le nom de l\'annonce',
        'feature4_desc': 'Parfait pour écrire à la main ou organiser les colis.',
        'feature5_title': 'Télécharge toutes les étiquettes dans un fichier ZIP',
        'feature5_desc': 'Un clic et vous avez tout, prêt à imprimer.',
        
        # Messages
        'success_message': 'Étiquettes traitées avec succès!',
        'error_message': 'Erreur lors du traitement',
        'no_labels_found': 'Aucune étiquette trouvée dans la période spécifiée',
        'enter_email_password': 'Entrez l\'email et le mot de passe avant de vérifier',
        'no_labels_found_period': 'Aucune étiquette trouvée dans la période sélectionnée',
        'found_labels_ready': 'Trouvé {count} étiquettes prêtes pour le téléchargement!',
        'error_verifying_labels': 'Erreur lors de la vérification des étiquettes',
        'connection_error_retry': 'Erreur de connexion. Réessayez plus tard.',
        'oauth_disconnect_confirm': 'Êtes-vous sûr de vouloir déconnecter Gmail?',
        'download_completed': 'Téléchargement terminé! Vérifiez votre dossier Téléchargements.',
        'no_labels_found_display': 'Aucune étiquette trouvée',
        'download_single': 'Télécharger',
        
        # Connection status messages
        'connection_success': 'Connexion Gmail réussie!',
        'connection_ready_message': 'Compte connecté avec succès. Vous pouvez maintenant rechercher les étiquettes.',
        'connecting_gmail': 'Connexion à Gmail en cours...',
        'connection_failed': 'Connexion Gmail échouée. Vérifiez email et mot de passe.',
        
        # Access data section
        'access_data': 'Données d\'Accès',
        'email': 'Email',
        'verify_credentials': 'Vérifier les Identifiants',
        'credentials_verified': 'Connecté',
        'credentials_verified_success': 'Identifiants Gmail vérifiés avec succès! Vous pouvez maintenant traiter les étiquettes.',
        'enter_credentials_verify': 'Saisissez email et mot de passe pour la vérification',
        'invalid_credentials': 'Identifiants invalides. Vérifiez email et mot de passe.',
        'connection_error': 'Erreur de connexion. Veuillez réessayer plus tard.',
        
        # Search interval section
        'search_interval': 'Intervalle de recherche',
        'search_explanation': 'Indique combien de jours en arrière l\'outil doit vérifier dans votre boîte Gmail pour trouver les étiquettes d\'expédition Vinted.',
        'useful_tip': 'Conseil utile:',
        'tip_description': 'Générez les étiquettes sur Vinted quand vous êtes vraiment prêt à expédier. Ainsi vous n\'avez qu\'à chercher "1 jour en arrière".',
        'days_selected': 'jours sélectionnés',
        
        # Section Étiquettes  
        'labels_section': 'Étiquettes',
        
        # Messages de progression
        'searching_labels': 'Recherche d\'étiquettes...',
        'processing_images': 'Traitement des images...',
        'preparing_download': 'Préparation du téléchargement...',
        'almost_ready': 'Presque prêt...',
        'label_ready': 'Prête',
        
        # Landing page footer & legal
        'access_password_label': 'Mot de Passe d\'Accès',
        'terms_service': 'Conditions d\'Utilisation',
        'privacy_policy_link': 'Politique de Confidentialité',
        'not_affiliated': 'Non affilié ni certifié par Vinted'
    },
    
    'es': {
        # Landing page
        'brand_subtitle': 'Descarga etiquetas de Vinted automáticamente',
        'password_placeholder': 'Ingresa la contraseña',
        'login_button': 'Iniciar sesión',
        'wrong_password': 'Contraseña incorrecta',
        
        # Dashboard
        'dashboard': 'Panel de control',
        'privacy_policy': 'Política de privacidad',
        'main_title': 'VLabel',
        'main_subtitle': 'Descarga y formatea automáticamente tus etiquetas Vinted',
        'email_label': 'Email Gmail',
        'email_placeholder': 'tu-email@gmail.com',
        'password_label': 'Contraseña de app Gmail',
        'password_help': 'Usa una contraseña específica de aplicación, no tu contraseña Gmail normal',
        'days_label': 'Días a buscar',
        'days_help': 'Número de días atrás para buscar emails (máx 30)',
        'title_label': 'Título personalizado (opcional)',
        'title_placeholder': 'Ej: ENVÍO VINTED',
        'title_help': 'Añade un título encima de cada etiqueta',
        'process_button': 'Procesar etiquetas',
        'processing': 'Procesando...',
        'download_button': 'Descargar ZIP',
        'how_it_works': 'Cómo funciona',
        'requirements': 'Requisitos',
        'how_to_use': 'Cómo usar',
        
        # Dashboard specific
        'dashboard_title': 'Panel VLabel',
        'logout': 'Cerrar sesión',
        'access_data': 'Datos de acceso',
        'email_field_label': 'Email',
        'email_help_text': 'Usa tu email que usas para Vinted',
        'password_field_label': 'Contraseña',
        'password_help_text': 'Usa una contraseña temporal de Gmail específica para este servicio para mantener segura tu contraseña principal - ',
        'temp_password_link': 'Cómo generar una contraseña temporal',
        'verify_before_email': 'Ingresa email y contraseña antes de verificar',
        
        # Sección Seguridad Gmail
        'security_privacy_title': 'Importante – Seguridad y Privacidad de Gmail',
        'security_access_description': 'Para funcionar, este servicio requiere acceso a los emails con etiquetas de envío de Vinted.',
        'security_no_main_password': 'Nunca se te pedirá tu contraseña principal de Google.',
        'security_app_password_desc': 'Se te pedirá generar una Contraseña de Aplicación temporal, una función oficial de Google.',
        'security_safe': 'Es segura – Es una contraseña dedicada solo a esta aplicación',
        'security_temporary': 'Es temporal – Puedes revocarla en cualquier momento desde tu cuenta de Google',
        'security_isolated': 'Está aislada – No da acceso completo a tu buzón, solo a las etiquetas',
        'security_revoke_info': 'Una vez eliminada la contraseña de aplicación, nadie podrá acceder más a tus etiquetas de Vinted.',
        
        # Guía Contraseña
        'generate_temp_password': 'Cómo Generar una Contraseña Temporal de Gmail',
        'what_is_app_password': '¿Qué es una Contraseña de Aplicación?',
        'app_password_description': 'Es una contraseña temporal que Google genera específicamente para esta aplicación. No es tu contraseña normal de Gmail.',
        'steps': 'Pasos:',
        'step1': 'Ve a la Configuración de Contraseña de App de Google',
        'step2': 'Inicia sesión en tu cuenta de Google si se solicita',
        'step3': 'Escribe "VLabel" como nombre de la app',
        'step4': 'Haz clic "Generar"',
        'step5': 'Copia la contraseña de 16 caracteres generada',
        'step6': 'Pega esta contraseña en el campo de arriba',
        'advantages': 'Ventajas:',
        'advantage_security': 'Seguridad: Tu contraseña principal permanece secreta',
        'advantage_control': 'Control: Puedes revocarla en cualquier momento',
        'advantage_specific': 'Específica: Funciona solo para esta app',
        'google_app_passwords_link': 'Ir a Contraseñas de App de Google',
        
        # Pie de página
        'vlabel_2025': 'VLabel 2025',
        'not_affiliated_vinted': 'Este servicio no está afiliado, aprobado, patrocinado ni respaldado por Vinted.',
        'trademarks_disclaimer': 'Todas las marcas, logos y nombres pertenecen a sus respectivos propietarios.',
        'labels_found': 'Etiquetas encontradas',
        'processing_in_progress': 'Procesamiento en curso',
        'download_preparation': 'Preparando descarga...',
        'gmail_requirements': 'La dirección de Gmail vinculada a tu cuenta de Vinted',
        'at_least_one_label': 'Para funcionar, las etiquetas deben haber sido ya generadas en Vinted',
        'insert_gmail_credentials': 'Conectar con contraseña de app',
        'select_days_range': 'Selecciona el rango de días',
        'verify_available_labels': 'Verificar etiquetas disponibles',
        'download_formatted_zip': 'Descargar ZIP con etiquetas formateadas',
        'one_day': '1 día',
        'five_days': '5 días',
        
        # OAuth
        'oauth_signin': 'Iniciar sesión con Google',
        'oauth_connected': 'Gmail Conectado',
        'oauth_disconnect': 'Desconectar Gmail',
        'account_section': 'Cuenta',
        'processing_section': 'Procesamiento de Etiquetas',
        
        # Features
        'features_title': 'Características',
        'feature1_title': 'Recupera automáticamente emails de Vinted',
        'feature1_desc': 'Solo obtiene emails con etiquetas de envío.',
        'feature2_title': 'Reconoce automáticamente el transportista',
        'feature2_desc': 'Soporta Poste Italiane, InPost, DHL, UPS y otros.',
        'feature3_title': 'Recorta la etiqueta al formato correcto',
        'feature3_desc': 'Sin márgenes innecesarios, listo para imprimir en 4x6 en las impresoras térmicas adhesivas más comunes.',
        'feature4_title': 'Añade el nombre del artículo',
        'feature4_desc': 'Perfecto para escribir a mano u organizar paquetes.',
        'feature5_title': 'Descarga todas las etiquetas en un archivo ZIP',
        'feature5_desc': 'Un clic y tienes todo, listo para imprimir.',
        
        # Messages
        'success_message': '¡Etiquetas procesadas exitosamente!',
        'error_message': 'Error durante el procesamiento',
        'no_labels_found': 'No se encontraron etiquetas en el período especificado',
        'enter_email_password': 'Ingresa email y contraseña antes de verificar',
        'no_labels_found_period': 'No se encontraron etiquetas en el período seleccionado',
        'found_labels_ready': '¡Encontradas {count} etiquetas listas para descargar!',
        'error_verifying_labels': 'Error al verificar las etiquetas',
        'connection_error_retry': 'Error de conexión. Inténtalo más tarde.',
        'oauth_disconnect_confirm': '¿Estás seguro de que quieres desconectar Gmail?',
        'download_completed': '¡Descarga completada! Revisa tu carpeta de Descargas.',
        'no_labels_found_display': 'No se encontraron etiquetas',
        'download_single': 'Descargar',
        
        # Connection status messages
        'connection_success': '¡Conexión Gmail exitosa!',
        'connection_ready_message': 'Cuenta conectada exitosamente. Ahora puedes buscar las etiquetas.',
        'connecting_gmail': 'Conectando a Gmail...',
        'connection_failed': 'Conexión Gmail fallida. Verifica email y contraseña.',
        
        # Access data section
        'access_data': 'Datos de Acceso',
        'email': 'Email',
        'verify_credentials': 'Verificar Credenciales',
        'credentials_verified': 'Conectado',
        'credentials_verified_success': '¡Credenciales Gmail verificadas correctamente! Ahora puedes procesar las etiquetas.',
        'enter_credentials_verify': 'Ingresa email y contraseña para la verificación',
        'invalid_credentials': 'Credenciales inválidas. Verifica email y contraseña.',
        'connection_error': 'Error de conexión. Inténtalo de nuevo más tarde.',
        
        # Search interval section
        'search_interval': 'Intervalo de búsqueda',
        'search_explanation': 'Indica cuántos días hacia atrás la herramienta debe verificar en tu bandeja de Gmail para encontrar las etiquetas de envío de Vinted.',
        'useful_tip': 'Consejo útil:',
        'tip_description': 'Genera las etiquetas en Vinted cuando realmente estés listo para enviar. Así solo necesitas buscar "1 día atrás".',
        'days_selected': 'días seleccionados',
        
        # Sección Etiquetas
        'labels_section': 'Etiquetas',
        
        # Mensajes de progreso
        'searching_labels': 'Buscando etiquetas...',
        'processing_images': 'Procesando imágenes...',
        'preparing_download': 'Preparando descarga...',
        'almost_ready': 'Casi listo...',
        'label_ready': 'Lista',
        
        # Landing page footer & legal
        'access_password_label': 'Contraseña de Acceso',
        'terms_service': 'Términos de Servicio',
        'privacy_policy_link': 'Política de Privacidad',
        'not_affiliated': 'No estamos afiliados ni certificados por Vinted'
    }
}

def get_text(key, lang='en'):
    """Get translated text for a given key and language"""
    return TRANSLATIONS.get(lang, {}).get(key, TRANSLATIONS.get('en', {}).get(key, key))

def get_available_languages():
    """Get list of available languages"""
    return {
        'en': 'English',
        'it': 'Italiano', 
        'fr': 'Français',
        'es': 'Español'
    }