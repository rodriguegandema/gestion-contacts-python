# Gestion Contacts — Python

Gestionnaire de contacts en ligne de commande, avec sauvegarde
persistante des données en JSON.

## ✨ Fonctionnalités

- **Ajouter** un contact (nom, numéro, information complémentaire)
- **Consulter** la liste de ses contacts
- **Supprimer** un contact précis (par index) ou tout effacer (`clear`)
- **Modifier** un contact *(à venir)*
- **Persistance** : les contacts sont automatiquement sauvegardés dans
  `data.json` et rechargés à chaque lancement

## 🛠️ Exécution

\`\`\`bash
python3 contacts.py
\`\`\`

## 📂 Fichiers

- `contacts.py` — logique principale (ajout, consultation, suppression,
  lecture/écriture JSON)
- `data.json` — fichier de sauvegarde généré automatiquement
