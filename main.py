import os
import csv
import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

# ========== CONFIGURATION ==========
# Paramètres SMTP Hostinger
SMTP_SERVER = "smtp.hostinger.com"
SMTP_PORT = 587

# Fichiers
CSV_FILE = "contacts.csv"          # Fichier CSV avec une colonne 'email' (et autres pour personnalisation)
HTML_TEMPLATE = "template.html"     # Template HTML avec variables {{ nom_colonne }}
EMAIL_SUBJECT = "Votre Newsletter du mois !"

# Délai entre chaque envoi (secondes) pour respecter les limites de débit
DELAY_BETWEEN_EMAILS = 2
# ====================================

# Charger les variables d'environnement depuis .env
load_dotenv()
EMAIL_LOGIN = os.getenv("EMAIL_LOGIN")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

def get_html_content():
    """Lit et retourne le contenu du template HTML."""
    with open(HTML_TEMPLATE, 'r', encoding='utf-8') as f:
        return f.read()

def personalize_html(html_template, row):
    """
    Remplace les variables {{ variable }} par les valeurs de la ligne CSV.
    Exemple : {{ nom }} devient row['nom']
    """
    personalized = html_template
    for key, value in row.items():
        personalized = personalized.replace('{{ ' + key + ' }}', value)
    return personalized

def send_email_smtp(recipient, subject, html_content):
    """Envoie un email via le serveur SMTP d'Hostinger."""
    try:
        # Créer le message multipart
        msg = MIMEMultipart('alternative')
        msg['From'] = EMAIL_LOGIN
        msg['To'] = recipient
        msg['Subject'] = subject

        # Version texte (au cas où le client mail ne supporte pas le HTML)
        text_part = MIMEText("Veuillez activer le HTML pour voir ce message.", 'plain')
        html_part = MIMEText(html_content, 'html')

        msg.attach(text_part)
        msg.attach(html_part)

        # Connexion au serveur SMTP et envoi
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()                     # Activer TLS
        server.login(EMAIL_LOGIN, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()

        print(f"✓ Email envoyé avec succès à {recipient}")
        return True
    except Exception as e:
        print(f"✗ Échec de l'envoi à {recipient}: {e}")
        return False

def main():
    """Fonction principale."""
    # Vérifier que les identifiants sont bien chargés
    if not EMAIL_LOGIN or not EMAIL_PASSWORD:
        print("Erreur : les variables EMAIL_LOGIN et EMAIL_PASSWORD doivent être définies dans le fichier .env")
        return

    # Vérifier que les fichiers existent
    if not os.path.isfile(CSV_FILE):
        print(f"Erreur : le fichier CSV '{CSV_FILE}' est introuvable.")
        return
    if not os.path.isfile(HTML_TEMPLATE):
        print(f"Erreur : le template HTML '{HTML_TEMPLATE}' est introuvable.")
        return

    html_template = get_html_content()
    sent_count = 0
    failed_count = 0

    # Lecture du fichier CSV
    with open(CSV_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        # Vérifier que la colonne 'email' existe
        if 'email' not in reader.fieldnames:
            print("Erreur : le fichier CSV doit contenir une colonne nommée 'email'.")
            return

        for row in reader:
            recipient_email = row.get('email')
            if not recipient_email:
                print("Ligne ignorée (email manquant)")
                continue

            # Personnaliser le HTML avec les données de la ligne
            personalized_html = personalize_html(html_template, row)

            # Envoyer
            if send_email_smtp(recipient_email, EMAIL_SUBJECT, personalized_html):
                sent_count += 1
            else:
                failed_count += 1

            # Pause pour respecter les limites de débit
            time.sleep(DELAY_BETWEEN_EMAILS)

    print(f"\n--- Récapitulatif ---")
    print(f"Envoyés avec succès : {sent_count}")
    print(f"Échecs : {failed_count}")

if __name__ == '__main__':
    main()