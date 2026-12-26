"""Données de l'application (en mémoire pour l'instant, SQLite plus tard)."""

COMPTES = {
    'admin@medora.ma': 'Admin2027',
}

PATIENTS = {}   # email -> informations du patient
MEDECINS = {}   # email -> informations du medecin
ADMINS = {}     # email -> informations de l'administrateur
CODE_ADMIN = 'MEDORA-2027'   

ESPACES = {
    'patient': {'titre': 'Patient', 'icone': 'person', 'couleur': '#1565c0', 'fond': '#e3f2fd',
                'texte': 'Prenez rendez-vous, consultez votre dossier et suivez votre santé.'},
    'medecin': {'titre': 'Médecin', 'icone': 'medical_services', 'couleur': '#00897b', 'fond': '#e0f2f1',
                'texte': 'Gérez votre planning, consultez vos patients et enregistrez vos consultations.'},
    'admin': {'titre': 'Administration', 'icone': 'admin_panel_settings', 'couleur': '#5e35b1', 'fond': '#ede7f6',
              'texte': "Gérez l'ensemble du système : utilisateurs, statistiques et paramètres."},
}

FONCTIONNALITES = {
    'patient': [('search', 'Trouver un médecin'), ('event', 'Mes rendez-vous'),
                ('folder_shared', 'Mon dossier médical'), ('smart_toy', 'Assistant IA')],
    'medecin': [('calendar_month', 'Mon planning'), ('groups', 'Mes patients'),
                ('edit_note', 'Consultations'), ('schedule', 'Mes disponibilités')],
    'admin': [('manage_accounts', 'Utilisateurs'), ('medical_services', 'Médecins'),
              ('insights', 'Statistiques'), ('picture_as_pdf', 'Rapports PDF')],
}
