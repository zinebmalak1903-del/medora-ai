"""Page d'inscription médecin (le compte reste « en attente » jusqu'à vérification par l'administration)."""
import re
from datetime import date
from pathlib import Path

from nicegui import ui

from donnees import COMPTES, MEDECINS
from style import style_general

VERT = '#00897b'
DOSSIER_PHOTOS = Path('uploads/photos')
SPECIALITES = ['Médecine générale', 'Cardiologie', 'Dermatologie', 'Ophtalmologie', 'Dentisterie',
               'Pédiatrie', 'Gynécologie', 'ORL', 'Gastro-entérologie', 'Neurologie', 'Psychiatrie']
NATIONALITES = ['Marocaine', 'Algérienne', 'Tunisienne', 'Française', 'Sénégalaise', 'Autre']
JOURS = ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam']
HEURES = [f'{h:02d}:{m:02d}' for h in range(7, 21) for m in (0, 30)]


def carte_section(icone, titre):
    """Carte blanche avec un titre coloré. S'utilise avec : with carte_section(...):"""
    carte = ui.card().classes('w-full p-0 gap-0 rounded-xl')
    with carte:
        with ui.row().classes('w-full items-center gap-2 px-4 py-3 bg-teal-50'):
            ui.icon(icone, size='28px').style(f'color: {VERT}')
            ui.label(titre).classes('text-lg font-semibold text-teal-900')
    return carte


def champ(label, placeholder=''):
    return ui.input(label, placeholder=placeholder).props('outlined dense').classes('w-full')


@ui.page('/inscription-medecin')
def inscription_medecin():
    style_general()
    photo = {'nom': None, 'contenu': None}     # photo gardée en mémoire jusqu'à l'inscription

    # ----- En-tête -----
    with ui.row().classes('w-full items-center bg-white shadow-sm px-8 py-3'):
        ui.icon('monitor_heart', size='40px', color='primary')
        ui.label('MEDORA AI').classes('text-2xl font-bold text-primary')
        ui.link('Accueil', '/').classes('ml-8 text-gray-600 no-underline')
        ui.link('Espace Patient', '/login?espace=patient').classes('text-gray-600 no-underline')
        ui.link('Espace Médecin', '/login?espace=medecin').classes('font-semibold no-underline') \
            .style(f'color: {VERT}')
        ui.space()
        ui.button('Connexion', icon='person', on_click=lambda: ui.navigate.to('/login?espace=medecin')) \
            .props('outline no-caps')

    with ui.row().classes('w-full justify-center items-start gap-6 p-6'):

        # ----- Panneau de gauche -----
        with ui.card().classes('w-72 p-6 gap-4 items-center text-center rounded-2xl') \
                .style('background: linear-gradient(180deg, #e0f2f1, #b2dfdb)'):
            with ui.element('div').classes('rounded-full p-8 bg-white'):
                ui.icon('medical_services', size='96px').style(f'color: {VERT}')
            ui.label('Rejoignez MEDORA AI').classes('text-2xl font-bold text-teal-900')
            ui.label('Partagez votre expertise pour une meilleure prise en charge médicale') \
                .classes('text-gray-700')
            with ui.column().classes('w-full gap-3 items-start text-left mt-2'):
                for icone, texte in [('verified_user', 'Compte sécurisé'),
                                     ('fact_check', 'Vérification des informations'),
                                     ('support_agent', 'Support dédié')]:
                    with ui.row().classes('items-center gap-2 no-wrap'):
                        ui.icon(icone, size='26px').style(f'color: {VERT}')
                        ui.label(texte)

        # ----- Formulaire -----
        with ui.card().classes('flex-1 min-w-[340px] max-w-6xl p-6 gap-5 rounded-2xl'):
            with ui.row().classes('items-center gap-3'):
                ui.icon('add_circle', size='44px').style(f'color: {VERT}')
                ui.label('Inscription Médecin').classes('text-3xl font-bold text-gray-900')

            with ui.row().classes('w-full gap-5 items-stretch'):

                # Informations personnelles
                with carte_section('person', 'Informations personnelles').classes('flex-1 min-w-[320px]'):
                    with ui.grid(columns=2).classes('w-full gap-3 p-4'):
                        nom = champ('Nom *', 'Votre nom')
                        prenom = champ('Prénom *', 'Votre prénom')
                        naissance = ui.input('Date de naissance *').props('outlined dense type=date stack-label') \
                            .classes('w-full')
                        with ui.column().classes('gap-0'):
                            ui.label('Sexe *').classes('text-sm text-gray-600')
                            sexe = ui.radio(['Homme', 'Femme']).props('inline')
                        cin = champ('CIN / N° d’identité *', 'Ex : AB123456')
                        nationalite = ui.select(NATIONALITES, label='Nationalité *').props('outlined dense') \
                            .classes('w-full')
                        adresse = champ('Adresse *', 'Votre adresse complète')
                        ville = champ('Ville *', 'Votre ville')
                        telephone = champ('Téléphone *', '06 12 34 56 78')
                        email = champ('Email *', 'exemple@domaine.com')
                        mot_de_passe = ui.input('Mot de passe *', password=True, password_toggle_button=True) \
                            .props('outlined dense').classes('w-full')
                        confirmation = ui.input('Confirmer le mot de passe *', password=True,
                                                password_toggle_button=True).props('outlined dense').classes('w-full')

                # Informations professionnelles
                with carte_section('work', 'Informations professionnelles').classes('flex-1 min-w-[320px]'):
                    with ui.grid(columns=2).classes('w-full gap-3 p-4'):
                        specialite = ui.select(SPECIALITES, label='Spécialité médicale *') \
                            .props('outlined dense').classes('w-full')
                        sous_specialite = champ('Sous-spécialité (optionnel)', 'Ex : Cardiologie pédiatrique')
                        diplome = champ('Diplôme *', 'Ex : Doctorat en médecine')
                        universite = champ('Université de formation *', "Nom de l'université")
                        annee = ui.number('Année d’obtention *', min=1960, max=date.today().year,
                                          format='%d').props('outlined dense').classes('w-full')
                        numero_ordre = champ('Numéro d’ordre des médecins *', "N° d'ordre")
                        experience = ui.number('Années d’expérience *', min=0, max=60, format='%d') \
                            .props('outlined dense').classes('w-full')
                        etablissement = champ('Établissement actuel *', 'Clinique / Hôpital')
                    biographie = ui.textarea('Biographie professionnelle *',
                                             placeholder='Parlez-nous de votre parcours et de votre expertise...') \
                        .props('outlined dense autogrow').classes('w-full px-4 pb-4')

            with ui.row().classes('w-full gap-5 items-stretch'):

                # Qualifications
                with carte_section('school', 'Qualifications et formations').classes('flex-1 min-w-[260px]'):
                    with ui.column().classes('w-full gap-3 p-4'):
                        diplomes_compl = champ('Diplômes complémentaires', 'Ex : DU, Attestation...')
                        formations = champ('Formations suivies', 'Ex : Formation en IA médicale...')

                # Disponibilités
                with carte_section('calendar_month', 'Disponibilités et rendez-vous').classes('flex-1 min-w-[300px]'):
                    with ui.column().classes('w-full gap-2 p-4'):
                        ui.label('Jours de travail *').classes('text-sm text-gray-600')
                        with ui.row().classes('gap-1'):
                            jours = {j: ui.checkbox(j, value=j != 'Sam') for j in JOURS}
                        with ui.row().classes('w-full gap-3 no-wrap'):
                            debut = ui.select(HEURES, value='08:00', label='Heure de début *') \
                                .props('outlined dense').classes('flex-1')
                            fin = ui.select(HEURES, value='17:00', label='Heure de fin *') \
                                .props('outlined dense').classes('flex-1')
                        with ui.row().classes('w-full items-center gap-3 no-wrap'):
                            duree = ui.select({15: '15 min', 20: '20 min', 30: '30 min', 45: '45 min', 60: '60 min'},
                                              value=30, label='Durée consultation *') \
                                .props('outlined dense').classes('flex-1')
                            en_ligne = ui.switch('Consultation en ligne', value=True).props('color=teal')

                # Documents
                with carte_section('description', 'Documents et informations complémentaires') \
                        .classes('flex-1 min-w-[300px]'):
                    with ui.column().classes('w-full gap-4 p-4'):
                        with ui.column().classes('gap-1 w-full'):
                            ui.label('Photo de profil *').classes('text-sm font-semibold')

                            async def photo_recue(e):
                                photo['nom'] = e.file.name
                                photo['contenu'] = await e.file.read()
                                ui.notify(f'Photo reçue : {e.file.name}', type='positive')

                            ui.upload(label='JPG, PNG', on_upload=photo_recue, auto_upload=True, max_files=1,
                                      max_file_size=5_000_000) \
                                .props('accept=".jpg,.jpeg,.png" flat bordered color=teal').classes('w-full')
                        with ui.column().classes('gap-0'):
                            ui.label('Pièces justificatives *').classes('text-sm font-semibold')
                            pieces = [ui.checkbox(t) for t in ['Diplôme médical', "Carte d'identité", "Numéro d'ordre"]]
                            ui.label('Cochez les documents que vous fournirez au centre.') \
                                .classes('text-xs text-gray-500')

            conditions = ui.checkbox("J'atteste l'exactitude des informations et j'accepte les conditions d'utilisation")

            # ----- Validation et création du compte -----
            def creer_compte():
                obligatoires = [nom, prenom, naissance, cin, adresse, ville, telephone, email, mot_de_passe,
                                specialite, diplome, universite, numero_ordre, etablissement, biographie]
                tel = (telephone.value or '').replace(' ', '')
                if not all(c.value for c in obligatoires) or not sexe.value or not nationalite.value \
                        or annee.value is None or experience.value is None:
                    ui.notify('Remplissez tous les champs obligatoires (*)', type='warning')
                elif not re.fullmatch(r'[\w.+-]+@[\w-]+\.[\w.]+', email.value):
                    ui.notify('Adresse e-mail invalide', type='negative')
                elif email.value in COMPTES:
                    ui.notify('Un compte existe déjà avec cet e-mail', type='negative')
                elif not (tel.isdigit() and len(tel) == 10 and tel[0] == '0'):
                    ui.notify('Téléphone invalide (10 chiffres, ex : 0612345678)', type='negative')
                elif len(mot_de_passe.value) < 8 or mot_de_passe.value.isalpha() or mot_de_passe.value.isdigit():
                    ui.notify('Mot de passe : 8 caractères minimum, avec lettres et chiffres', type='negative')
                elif mot_de_passe.value != confirmation.value:
                    ui.notify('Les mots de passe ne correspondent pas', type='negative')
                elif not any(c.value for c in jours.values()):
                    ui.notify('Choisissez au moins un jour de travail', type='warning')
                elif debut.value >= fin.value:
                    ui.notify("L'heure de fin doit être après l'heure de début", type='negative')
                elif not photo['contenu']:
                    ui.notify('Ajoutez une photo de profil', type='warning')
                elif not all(c.value for c in pieces):
                    ui.notify('Cochez les pièces justificatives', type='warning')
                elif not conditions.value:
                    ui.notify('Veuillez accepter les conditions', type='warning')
                else:
                    # enregistrement de la photo sur le disque
                    DOSSIER_PHOTOS.mkdir(parents=True, exist_ok=True)
                    extension = Path(photo['nom']).suffix.lower() or '.jpg'
                    chemin_photo = DOSSIER_PHOTOS / f"{email.value.replace('@', '_')}{extension}"
                    chemin_photo.write_bytes(photo['contenu'])

                    jours_choisis = [j for j, c in jours.items() if c.value]
                    COMPTES[email.value] = mot_de_passe.value
                    MEDECINS[email.value] = {
                        'nom': f'Dr {prenom.value} {nom.value}', 'specialite': specialite.value,
                        'sous_specialite': sous_specialite.value, 'telephone': tel,
                        'cabinet': etablissement.value, 'ville': ville.value, 'adresse': adresse.value,
                        'naissance': naissance.value, 'sexe': sexe.value, 'cin': cin.value,
                        'nationalite': nationalite.value, 'diplome': diplome.value,
                        'universite': universite.value, 'annee': int(annee.value),
                        'numero_ordre': numero_ordre.value, 'experience': int(experience.value),
                        'biographie': biographie.value, 'diplomes_compl': diplomes_compl.value,
                        'formations': formations.value,
                        'horaires': f"{', '.join(jours_choisis)} · {debut.value} – {fin.value}",
                        'duree': duree.value, 'en_ligne': en_ligne.value,
                        'photo': str(chemin_photo), 'statut': 'en attente',
                    }
                    ui.notify('Compte créé ! Il sera vérifié par l’administration.', type='positive')
                    ui.timer(2, lambda: ui.navigate.to('/login?espace=medecin'), once=True)

            with ui.row().classes('w-full justify-center'):
                ui.button('Créer mon compte', icon='check_circle', on_click=creer_compte) \
                    .props('unelevated rounded size=lg no-caps text-color=white') \
                    .style(f'background: {VERT} !important; min-width: 280px')