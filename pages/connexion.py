"""Page de connexion."""
from nicegui import app, ui

from donnees import COMPTES, ESPACES
from style import style_general


@ui.page('/login')
def connexion(espace: str = 'patient'):
    style_general()
    e = ESPACES.get(espace, ESPACES['patient'])

    # ----- Carte de connexion -----
    with ui.column().classes('w-full min-h-screen items-center justify-center'):
        with ui.card().classes('w-full max-w-md p-8 gap-4'):
            ui.link('← Retour', '/').classes('text-sm text-gray-500 no-underline')
            with ui.row().classes('items-center gap-2'):
                ui.icon('monitor_heart', size='40px', color='primary')
                ui.label('MEDORA AI').classes('text-3xl font-bold text-primary')
            with ui.row().classes('items-center gap-2'):
                ui.icon(e['icone'], size='28px').style(f'color: {e["couleur"]}')
                ui.label(f'Connexion · Espace {e["titre"]}').classes('text-xl font-semibold')

            email = ui.input('E-mail').props('outlined').classes('w-full')
            password = ui.input('Mot de passe', password=True,
                                password_toggle_button=True).props('outlined').classes('w-full')

            def se_connecter():
                if not email.value or not password.value:
                    ui.notify('Remplissez tous les champs', type='warning')
                elif email.value not in COMPTES:
                    ui.notify("Ce compte n'existe pas", type='negative')
                elif COMPTES[email.value] != password.value:
                    ui.notify('Mot de passe incorrect', type='negative')
                else:
                    app.storage.user['email'] = email.value
                    app.storage.user['espace'] = espace
                    ui.navigate.to('/tableau-de-bord')

            ui.button('Se connecter', on_click=se_connecter).classes('w-full') \
                .props('unelevated size=lg').style(f'background: {e["couleur"]} !important')

            with ui.row().classes('w-full justify-center items-center gap-1'):
                ui.label('Pas encore de compte ?')
                ui.button('Créer un compte', on_click=lambda: ui.navigate.to({'patient': '/inscription', 'medecin': '/inscription-medecin', 'admin': '/inscription-admin'}[espace]))\
                    .props('flat dense no-caps')
