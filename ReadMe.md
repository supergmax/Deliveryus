# Envoi de Newsletter Maison avec Python et Hostinger

Ce projet vous permet d'envoyer des newsletters personnalisées en HTML à une liste de contacts (fichier CSV) en utilisant votre propre domaine hébergé chez **Hostinger**. Le script utilise le serveur SMTP d'Hostinger pour garantir une bonne délivrabilité, à condition de respecter scrupuleusement les limites et les bonnes pratiques.

---

## ⚠️ Prérequis et limites importantes

### 1. Plan email Hostinger
Les envois sont limités par jour et par compte email :

| Plan email | Limite quotidienne |
|------------|---------------------|
|Semaine 1 : |20-30 emails/jour |
|Semaine 2 : |50-80 emails/jour |
|Semaine 3 : |100-150 emails/jour |
|Semaine 4+ :| 1000/j |

👉 **Vérifiez votre plan** dans votre hPanel (Emails > Gérer) avant de commencer.

### 2. Authentification du domaine (SPF, DKIM, DMARC)
Pour que vos emails arrivent dans la boîte de réception (et non en spam), vous **devez** configurer ces enregistrements DNS.  
Si votre domaine utilise les serveurs de noms Hostinger, activez l’option **« Connecter un domaine »** dans la section Emails – cela configure automatiquement SPF et DKIM.  
Sinon, ajoutez manuellement ces entrées dans votre zone DNS :

| Type | Nom/Hôte | Valeur |
|------|----------|--------|
| TXT | `@` | `v=spf1 include:_spf.reach.hostinger.com ~all` |
| CNAME | `reach-a._domainkey` | `reach-a.dkim.reach.hostinger.com` |
| CNAME | `reach-b._domainkey` | `reach-b.dkim.reach.hostinger.com` |
| TXT | `_dmarc` | `v=DMARC1; p=none` |

> **Important** : Un seul enregistrement SPF par domaine. Si vous en avez déjà un (par exemple pour Titan), **fusionnez-les** en une seule ligne.

### 3. Liste de contacts (opt-in obligatoire)
- N’envoyez **jamais** à des personnes qui ne vous ont pas donné leur consentement explicite.
- Incluez toujours un **lien de désabonnement** clair et fonctionnel.
- Nettoyez régulièrement votre liste des adresses invalides.

---

## 📦 Installation

### 1. Cloner / télécharger les fichiers
Placez les deux fichiers suivants dans un même dossier :
- `email_newsletter.py`
- `README.md`

### 2. Installer Python 3 et pip
Assurez-vous d’avoir Python 3.6 ou supérieur installé.

### 3. Installer les dépendances
Le script nécessite la bibliothèque `python-dotenv` pour lire le fichier de configuration sécurisé.

```bash
pip install python-dotenv