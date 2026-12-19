"""Page d'inscription patient."""
from nicegui import ui

from donnees import COMPTES, PATIENTS
from style import style_general


@ui.page('/inscription')
def inscription():
    style_general()

    # ----- En-tête -----
    with ui.row().classes('w-full items-center bg-white shadow-sm px-8 py-3'):
        ui.icon('monitor_heart', size='40px', color='primary')
        ui.label('MEDORA AI').classes('text-2xl font-bold text-primary')
        ui.label('|  Votre santé, notre priorité 💙').classes('italic text-primary ml-4')
        ui.space()
        ui.button("Retour à l'accueil", icon='home', on_click=lambda: ui.navigate.to('/')) \
            .props('outline no-caps')

    with ui.row().classes('w-full justify-center items-start gap-6 p-6 no-wrap'):

        # ----- Panneau de gauche -----
        with ui.card().classes('w-80 p-6 gap-4 items-center text-center rounded-2xl') \
                .style('background: linear-gradient(180deg, #e3f2fd, #bbdefb)'):
            ui.label('MEDORA AI').classes('text-3xl font-bold italic text-primary')
            ui.label('Prenez soin de vous, on s’occupe du reste 💙').classes('text-lg italic text-blue-900')
            with ui.element('div').classes('rounded-full p-8 bg-white'):
                ui.icon('health_and_safety', size='96px', color='primary')
            with ui.card().classes('w-full p-4 gap-2 items-start text-left'):
                ui.label('Avantages pour nos patients :').classes('font-bold')
                for avantage in ['Créer votre dossier médical', 'Prendre rendez-vous en ligne',
                                 'Consulter vos informations de santé', 'Recevoir des rappels et notifications',
                                 "Bénéficier d'un assistant IA"]:
                    with ui.row().classes('items-center gap-2 no-wrap'):
                        ui.icon('check_circle', color='positive')
                        ui.label(avantage).classes('text-sm')

        # ----- Formulaire -----
        with ui.card().classes('flex-1 max-w-4xl p-0 rounded-2xl overflow-hidden'):

            with ui.row().classes('w-full items-center gap-4 p-5 bg-primary text-white'):
                ui.icon('person_add', size='40px')
                with ui.column().classes('gap-0'):
                    ui.label('Inscription Patient').classes('text-2xl font-bold')
                    ui.label('Créez votre compte et votre dossier médical en quelques étapes')

            with ui.column().classes('w-full p-6 gap-3'):

                def titre_section(icone, texte):
                    with ui.row().classes('w-full items-center gap-2 px-3 py-2 rounded-lg bg-blue-50'):
                        ui.icon(icone, color='primary')
                        ui.label(texte).classes('font-semibold text-blue-900')

                # Section 1 : informations personnelles
                titre_section('person', 'Informations personnelles')
                with ui.grid(columns=2).classes('w-full gap-4'):
                    nom = ui.input('Nom complet *', placeholder='Entrez votre nom et prénom') \
                        .props('outlined dense').classes('w-full')
                    email = ui.input('Adresse e-mail *', placeholder='exemple@domaine.com') \
                        .props('outlined dense').classes('w-full')
                    telephone = ui.input('Numéro de téléphone *', placeholder='06 12 34 56 78') \
                        .props('outlined dense').classes('w-full')
                    naissance = ui.input('Date de naissance *').props('outlined dense type=date stack-label') \
                        .classes('w-full')
                    with ui.column().classes('gap-0'):
                        ui.label('Sexe *').classes('text-sm text-gray-600')
                        sexe = ui.radio(['Homme', 'Femme']).props('inline')
                    adresse = ui.input('Adresse *', placeholder='Votre adresse complète') \
                        .props('outlined dense').classes('w-full')

                # Section 2 : compte sécurisé
                titre_section('lock', 'Compte sécurisé')
                with ui.grid(columns=2).classes('w-full gap-4'):
                    mot_de_passe = ui.input('Mot de passe *', password=True, password_toggle_button=True,
                                            placeholder='8 caractères, une lettre et un chiffre') \
                        .props('outlined dense').classes('w-full')
                    confirmation = ui.input('Confirmer le mot de passe *', password=True,
                                            password_toggle_button=True) \
                        .props('outlined dense').classes('w-full')

                # Section 3 : dossier médical (facultatif)
                titre_section('folder_shared', 'Votre dossier médical (facultatif)')
                with ui.grid(columns=2).classes('w-full gap-4'):
                    antecedents = ui.input('Antécédents médicaux', placeholder='Ex : diabète, hypertension...') \
                        .props('outlined dense').classes('w-full')
                    allergies = ui.input('Allergies', placeholder='Ex : pénicilline, fruits de mer...') \
                        .props('outlined dense').classes('w-full')
                    infos = ui.input('Informations supplémentaires', placeholder='Autres informations utiles...') \
                        .props('outlined dense').classes('w-full')
                    groupe = ui.select(['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
                                       label='Groupe sanguin').props('outlined dense').classes('w-full')

                conditions = ui.checkbox("J'accepte les conditions d'utilisation et la politique de confidentialité")

                def s_inscrire():
                    tel = (telephone.value or '').replace(' ', '')
                    if not all([nom.value, email.value, telephone.value, naissance.value,
                                sexe.value, adresse.value, mot_de_passe.value]):
                        ui.notify('Remplissez tous les champs obligatoires (*)', type='warning')
                    elif '@' not in email.value or '.' not in email.value:
                        ui.notify('Adresse e-mail invalide', type='negative')
                    elif email.value in COMPTES:
                        ui.notify('Un compte existe déjà avec cet e-mail', type='negative')
                    elif not (tel.isdigit() and len(tel) == 10 and tel[0] == '0'):
                        ui.notify('Téléphone invalide (10 chiffres, ex : 0612345678)', type='negative')
                    elif len(mot_de_passe.value) < 8 or mot_de_passe.value.isalpha() or mot_de_passe.value.isdigit():
                        ui.notify('Mot de passe : 8 caractères minimum, avec lettres et chiffres', type='negative')
                    elif mot_de_passe.value != confirmation.value:
                        ui.notify('Les mots de passe ne correspondent pas', type='negative')
                    elif not conditions.value:
                        ui.notify("Veuillez accepter les conditions d'utilisation", type='warning')
                    else:
                        COMPTES[email.value] = mot_de_passe.value
                        PATIENTS[email.value] = {
                            'nom': nom.value, 'telephone': tel, 'naissance': naissance.value,
                            'sexe': sexe.value, 'adresse': adresse.value,
                            'antecedents': antecedents.value, 'allergies': allergies.value,
                            'infos': infos.value, 'groupe': groupe.value,
                        }
                        ui.notify(f'Compte créé, bienvenue {nom.value} ! Connectez-vous.', type='positive')
                        ui.timer(1.5, lambda: ui.navigate.to('/login?espace=patient'), once=True)

                ui.button("S'inscrire", icon='person_add', on_click=s_inscrire) \
                    .classes('w-full').props('unelevated size=lg no-caps')
                with ui.row().classes('w-full justify-center items-center gap-1'):
                    ui.label('Déjà inscrit ?')
                    ui.button('Se connecter', on_click=lambda: ui.navigate.to('/login?espace=patient')) \
                        .props('flat dense no-caps')
