"""Page d'accueil : choix de l'espace (patient, médecin, administration)."""
from nicegui import ui

from donnees import ESPACES
from style import style_general


@ui.page('/')
def accueil():
    style_general()

    # ----- En-tête -----
    with ui.row().classes('w-full items-center bg-white shadow-sm px-8 py-3'):
        ui.icon('monitor_heart', size='40px', color='primary')
        ui.label('MEDORA AI').classes('text-2xl font-bold text-primary')
        ui.link('Accueil', '/').classes('ml-8 font-semibold text-primary no-underline')
        ui.link('À propos', '#').classes('text-gray-600 no-underline')
        ui.link('Aide', '#').classes('text-gray-600 no-underline')
        ui.space()
        ui.label('Votre santé, notre priorité 💙').classes('italic text-primary')

    # ----- Titre -----
    with ui.column().classes('w-full items-center gap-2 mt-10'):
        ui.html('<h1 class="text-5xl font-bold text-gray-900">Bienvenue sur '
                '<span class="text-blue-700">MEDORA AI</span></h1>')
        ui.label('Une plateforme intelligente pour une meilleure prise en charge médicale') \
            .classes('text-xl text-gray-700')
        ui.label('Veuillez sélectionner votre espace :') \
            .classes('mt-6 px-6 py-2 rounded-full bg-blue-100 text-blue-900 text-lg font-semibold')

    # ----- Les 3 cartes -----
    with ui.row().classes('w-full justify-center gap-8 mt-8 px-4'):
        for cle, e in ESPACES.items():
            with ui.card().classes('w-80 items-center text-center p-8 gap-4 rounded-2xl') \
                    .style(f'border: 2px solid {e["couleur"]}55; background: {e["fond"]}'):
                with ui.element('div').classes('rounded-full p-6').style(f'background: {e["couleur"]}22'):
                    ui.icon(e['icone'], size='64px').style(f'color: {e["couleur"]}')
                ui.label(e['titre']).classes('text-2xl font-bold').style(f'color: {e["couleur"]}')
                ui.label(e['texte']).classes('text-gray-700 min-h-[72px]')
                ui.button('Choisir',
                          on_click=lambda c=cle: ui.navigate.to(f'/login?espace={c}')) \
                    .props('icon-right=arrow_forward rounded unelevated no-caps size=lg text-color=white') \
                    .style(f'background: {e["couleur"]} !important; width: 180px')

    # ----- Pied de page -----
    with ui.row().classes('w-full justify-center gap-12 mt-12 mb-8 text-gray-700'):
        for icone, texte in [('verified_user', 'Sécurité garantie'),
                             ('bolt', 'Accès rapide'),
                             ('handshake', 'Soins de qualité')]:
            with ui.row().classes('items-center gap-2'):
                ui.icon(icone, size='28px', color='primary')
                ui.label(texte).classes('text-lg')
