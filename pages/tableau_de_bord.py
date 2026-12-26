"""Tableau de bord de chaque espace, après connexion."""
from nicegui import app, ui

from donnees import ESPACES, FONCTIONNALITES, PATIENTS
from style import style_general


@ui.page('/tableau-de-bord')
def tableau_de_bord():
    style_general()
    email = app.storage.user.get('email')
    espace = app.storage.user.get('espace')
    if not email:                                   # pas connecté -> retour à l'accueil
        ui.navigate.to('/')
        return
    e = ESPACES[espace]
    nom = PATIENTS.get(email, {}).get('nom', email)

    def se_deconnecter():
        app.storage.user.clear()
        ui.navigate.to('/')

    # ----- En-tête -----
    with ui.row().classes('w-full items-center bg-white shadow-sm px-8 py-3'):
        ui.icon('monitor_heart', size='40px', color='primary')
        ui.label('MEDORA AI').classes('text-2xl font-bold text-primary')
        ui.label(f'Espace {e["titre"]}').classes('ml-4 px-3 py-1 rounded-full text-white') \
            .style(f'background: {e["couleur"]}')
        ui.space()
        ui.icon('account_circle', size='32px').style(f'color: {e["couleur"]}')
        ui.label(nom).classes('font-semibold')
        ui.button('Déconnexion', icon='logout', on_click=se_deconnecter).props('flat no-caps color=negative')

    with ui.column().classes('w-full max-w-6xl mx-auto p-8 gap-6'):
        ui.label(f'Bonjour {nom} 👋').classes('text-3xl font-bold text-gray-900')
        ui.label('Bienvenue dans votre espace. Que souhaitez-vous faire ?').classes('text-gray-600')

        # ----- Cartes des fonctionnalités -----
        with ui.row().classes('w-full gap-6'):
            for icone, titre in FONCTIONNALITES[espace]:
                with ui.card().classes('w-60 items-center text-center p-6 gap-3 cursor-pointer hover:shadow-lg') \
                        .on('click', lambda t=titre: ui.navigate.to('/assistant') if t == 'Assistant IA' else ui.notify(f'{t} : bientôt disponible', type='info')):
                    with ui.element('div').classes('rounded-full p-4').style(f'background: {e["fond"]}'):
                        ui.icon(icone, size='40px').style(f'color: {e["couleur"]}')
                    ui.label(titre).classes('text-lg font-semibold')

        # ----- Informations du patient -----
        if espace == 'patient' and email in PATIENTS:
            p = PATIENTS[email]
            with ui.card().classes('w-full p-6 gap-2'):
                ui.label('Mes informations').classes('text-xl font-semibold')
                for label, valeur in [('E-mail', email), ('Téléphone', p['telephone']),
                                      ('Date de naissance', p['naissance']), ('Sexe', p['sexe']),
                                      ('Adresse', p['adresse']), ('Groupe sanguin', p['groupe'] or '—'),
                                      ('Allergies', p['allergies'] or '—')]:
                    with ui.row().classes('gap-2'):
                        ui.label(f'{label} :').classes('font-semibold w-40')
                        ui.label(valeur)
