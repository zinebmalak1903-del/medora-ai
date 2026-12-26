"""Page d'inscription administrateur (protégée par un code d'autorisation du centre)."""
import re
from pathlib import Path

from nicegui import ui

from donnees import ADMINS, CODE_ADMIN, COMPTES
from style import style_general

VIOLET = '#5e35b1'
DOSSIER_PHOTOS = Path('uploads/photos')
POSTES = ['Directeur / Directrice', 'Responsable administratif', 'Secrétaire médical(e)',
          'Responsable informatique', 'Agent d’accueil', 'Comptable']
SERVICES = ['Direction', 'Accueil', 'Ressources humaines', 'Informatique', 'Finance', 'Qualité']
PERMISSIONS = ['Gestion des utilisateurs', 'Gestion des médecins', 'Statistiques', 'Rapports PDF']


def carte_section(icone, titre):
    """Carte blanche avec un titre coloré. S'utilise avec : with carte_section(...):"""
    carte = ui.card().classes('w-full p-0 gap-0 rounded-xl')
    with carte:
        with ui.row().classes('w-full items-center gap-2 px-4 py-3 bg-deep-purple-50'):
            ui.icon(icone, size='28px').style(f'color: {VIOLET}')
            ui.label(titre).classes('text-lg font-semibold').style('color: #311b92')
    return carte


def champ(label, placeholder=''):
    return ui.input(label, placeholder=placeholder).props('outlined dense').classes('w-full')


@ui.page('/inscription-admin')
def inscription_admin():
    style_general()
    photo = {'nom': None, 'contenu': None}

    # ----- En-tête -----
    with ui.row().classes('w-full items-center bg-white shadow-sm px-8 py-3'):
        ui.icon('monitor_heart', size='40px', color='primary')
        ui.label('MEDORA AI').classes('text-2xl font-bold text-primary')
        ui.link('Accueil', '/').classes('ml-8 text-gray-600 no-underline')
        ui.link('Espace Patient', '/login?espace=patient').classes('text-gray-600 no-underline')
        ui.link('Espace Médecin', '/login?espace=medecin').classes('text-gray-600 no-underline')
        ui.link('Administration', '/login?espace=admin').classes('font-semibold no-underline') \
            .style(f'color: {VIOLET}')
        ui.space()
        ui.button('Connexion', icon='person', on_click=lambda: ui.navigate.to('/login?espace=admin')) \
            .props('outline no-caps')

    with ui.row().classes('w-full justify-center items-start gap-6 p-6'):

        # ----- Panneau de gauche -----
        with ui.card().classes('w-72 p-6 gap-4 items-center text-center rounded-2xl') \
                .style('background: linear-gradient(180deg, #ede7f6, #d1c4e9)'):
            with ui.element('div').classes('rounded-full p-8 bg-white'):
                ui.icon('admin_panel_settings', size='96px').style(f'color: {VIOLET}')
            ui.label('Rejoignez l’équipe MEDORA AI').classes('text-2xl font-bold').style('color: #311b92')
            ui.label('Gérez le centre médical : utilisateurs, médecins, statistiques et rapports') \
                .classes('text-gray-700')
            with ui.column().classes('w-full gap-3 items-start text-left mt-2'):
                for icone, texte in [('lock', 'Accès protégé par code'),
                                     ('fact_check', 'Validation par la direction'),
                                     ('support_agent', 'Support dédié')]:
                    with ui.row().classes('items-center gap-2 no-wrap'):
                        ui.icon(icone, size='26px').style(f'color: {VIOLET}')
                        ui.label(texte)

        # ----- Formulaire -----
        with ui.card().classes('flex-1 min-w-[340px] max-w-6xl p-6 gap-5 rounded-2xl'):
            with ui.row().classes('items-center gap-3'):
                ui.icon('add_circle', size='44px').style(f'color: {VIOLET}')
                ui.label('Inscription Administration').classes('text-3xl font-bold text-gray-900')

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
                        ville = champ('Ville *', 'Votre ville')
                        telephone = champ('Téléphone *', '06 12 34 56 78')
                        email = champ('Email professionnel *', 'prenom.nom@medora.ma')
                        mot_de_passe = ui.input('Mot de passe *', password=True, password_toggle_button=True) \
                            .props('outlined dense').classes('w-full')
                        confirmation = ui.input('Confirmer le mot de passe *', password=True,
                                                password_toggle_button=True).props('outlined dense').classes('w-full')

                # Informations professionnelles
                with carte_section('work', 'Informations professionnelles').classes('flex-1 min-w-[320px]'):
                    with ui.grid(columns=2).classes('w-full gap-3 p-4'):
                        poste = ui.select(POSTES, label='Poste / Fonction *').props('outlined dense') \
                            .classes('w-full')
                        service = ui.select(SERVICES, label='Service *').props('outlined dense').classes('w-full')
                        matricule = champ('Matricule *', 'Ex : ADM-0012')
                        prise_fonction = ui.input('Date de prise de fonction *') \
                            .props('outlined dense type=date stack-label').classes('w-full')
                        etablissement = champ('Établissement *', 'Nom du centre / clinique')
                        bureau = champ('Bureau (optionnel)', 'Ex : Bureau 204')
                    missions = ui.textarea('Missions principales *',
                                           placeholder='Décrivez vos responsabilités dans le centre...') \
                        .props('outlined dense autogrow').classes('w-full px-4 pb-4')

            with ui.row().classes('w-full gap-5 items-stretch'):

                # Accès et permissions
                with carte_section('key', 'Accès et permissions').classes('flex-1 min-w-[280px]'):
                    with ui.column().classes('w-full gap-2 p-4'):
                        ui.label('Niveau d’accès *').classes('text-sm text-gray-600')
                        niveau = ui.radio(['Administrateur', 'Super administrateur'],
                                          value='Administrateur').props('inline')
                        ui.label('Permissions demandées *').classes('text-sm text-gray-600 mt-2')
                        permissions = {p: ui.checkbox(p) for p in PERMISSIONS}

                # Sécurité
                with carte_section('shield', 'Sécurité').classes('flex-1 min-w-[280px]'):
                    with ui.column().classes('w-full gap-3 p-4'):
                        code = ui.input('Code d’autorisation du centre *', password=True,
                                        password_toggle_button=True).props('outlined dense').classes('w-full')
                        ui.label('Ce code est fourni par la direction du centre médical.') \
                            .classes('text-xs text-gray-500')
                        double_auth = ui.switch('Activer la double authentification (bientôt)', value=False) \
                            .props('color=deep-purple')

                # Documents
                with carte_section('description', 'Documents').classes('flex-1 min-w-[280px]'):
                    with ui.column().classes('w-full gap-3 p-4'):
                        ui.label('Photo de profil *').classes('text-sm font-semibold')

                        async def photo_recue(e):
                            photo['nom'] = e.file.name
                            photo['contenu'] = await e.file.read()
                            ui.notify(f'Photo reçue : {e.file.name}', type='positive')

                        ui.upload(label='JPG, PNG', on_upload=photo_recue, auto_upload=True, max_files=1,
                                  max_file_size=5_000_000) \
                            .props('accept=".jpg,.jpeg,.png" flat bordered color=deep-purple').classes('w-full')
                        ui.label('Pièces justificatives *').classes('text-sm font-semibold')
                        pieces = [ui.checkbox(t) for t in ["Carte d'identité", 'Attestation de travail']]

            conditions = ui.checkbox("J'atteste l'exactitude des informations et je m'engage à respecter "
                                     "la confidentialité des données médicales")

            # ----- Validation et création du compte -----
            def creer_compte():
                obligatoires = [nom, prenom, naissance, cin, ville, telephone, email, mot_de_passe,
                                poste, service, matricule, prise_fonction, etablissement, missions, code]
                tel = (telephone.value or '').replace(' ', '')
                if not all(c.value for c in obligatoires) or not sexe.value:
                    ui.notify('Remplissez tous les champs obligatoires (*)', type='warning')
                elif code.value != CODE_ADMIN:
                    ui.notify('Code d’autorisation incorrect', type='negative')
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
                elif not any(c.value for c in permissions.values()):
                    ui.notify('Choisissez au moins une permission', type='warning')
                elif not photo['contenu']:
                    ui.notify('Ajoutez une photo de profil', type='warning')
                elif not all(c.value for c in pieces):
                    ui.notify('Cochez les pièces justificatives', type='warning')
                elif not conditions.value:
                    ui.notify('Veuillez accepter les conditions', type='warning')
                else:
                    DOSSIER_PHOTOS.mkdir(parents=True, exist_ok=True)
                    extension = Path(photo['nom']).suffix.lower() or '.jpg'
                    chemin_photo = DOSSIER_PHOTOS / f"{email.value.replace('@', '_')}{extension}"
                    chemin_photo.write_bytes(photo['contenu'])

                    COMPTES[email.value] = mot_de_passe.value
                    ADMINS[email.value] = {
                        'nom': f'{prenom.value} {nom.value}', 'naissance': naissance.value,
                        'sexe': sexe.value, 'cin': cin.value, 'ville': ville.value, 'telephone': tel,
                        'poste': poste.value, 'service': service.value, 'matricule': matricule.value,
                        'prise_fonction': prise_fonction.value, 'etablissement': etablissement.value,
                        'bureau': bureau.value, 'missions': missions.value, 'niveau': niveau.value,
                        'permissions': [p for p, c in permissions.items() if c.value],
                        'double_auth': double_auth.value, 'photo': str(chemin_photo),
                        'statut': 'en attente',
                    }
                    ui.notify('Compte créé ! Il sera validé par la direction.', type='positive')
                    ui.timer(2, lambda: ui.navigate.to('/login?espace=admin'), once=True)

            with ui.row().classes('w-full justify-center'):
                ui.button('Créer mon compte', icon='check_circle', on_click=creer_compte) \
                    .props('unelevated rounded size=lg no-caps text-color=white') \
                    .style(f'background: {VIOLET} !important; min-width: 280px')