"""Assistant IA (chatbot Gemini) : oriente le patient vers la bonne spécialité, sans poser de diagnostic."""
import os
import re

from dotenv import load_dotenv
from google import genai
from google.genai import types
from nicegui import app, run, ui

from style import style_general

from pathlib import Path
load_dotenv(Path(__file__).resolve().parent.parent / '.env')   # lit la clé dans le fichier .env
MODELE = os.getenv('GEMINI_MODEL', 'gemini-3.6-flash')

CONSIGNES = """Tu es l'assistant médical de MEDORA AI, un centre médical au Maroc.
Ton rôle : écouter les symptômes du patient et l'orienter vers la bonne spécialité
(Médecine générale, Cardiologie, Dermatologie, Ophtalmologie, Dentisterie, Pédiatrie,
Gynécologie, ORL, Gastro-entérologie, Neurologie, Psychiatrie).
Règles :
- Tu ne poses JAMAIS de diagnostic et tu ne prescris JAMAIS de médicament.
- Pose au maximum 2 questions courtes pour mieux comprendre.
- Termine par : « Spécialité conseillée : ... » et propose de prendre rendez-vous.
- Réponds dans la langue du patient (français, darija ou arabe), en phrases simples.
- Si tu ne sais pas, conseille la Médecine générale."""

# Signes d'urgence : on répond tout de suite, sans attendre l'IA
URGENCE = re.compile(r"douleur (à la|a la|dans la) poitrine|(arrive (pas|plus)|du mal|difficult[ée]|peine) [àa] respirer"
                     r"|perte de connaissance|évanoui|evanoui|saigne beaucoup|hémorragie|hemorragie|avc"
                     r"|paralys|suicid|me tuer", re.IGNORECASE)

CHATS = {}      # une conversation Gemini par utilisateur connecté


CLIENT = None   # un seul client Gemini pour toute l'application


def obtenir_chat(email):
    """Crée (une seule fois) la conversation Gemini de cet utilisateur."""
    global CLIENT
    if CLIENT is None:
        CLIENT = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
    if email not in CHATS:
        CHATS[email] = CLIENT.chats.create(
            model=MODELE, config=types.GenerateContentConfig(system_instruction=CONSIGNES))
    return CHATS[email]


@ui.page('/assistant')
def assistant():
    email = app.storage.user.get('email')
    if not email:                       # pas connecté -> retour à l'accueil
        ui.navigate.to('/')
        return
    style_general()

    with ui.row().classes('w-full items-center bg-white shadow-sm px-8 py-3'):
        ui.icon('monitor_heart', size='40px', color='primary')
        ui.label('MEDORA AI').classes('text-2xl font-bold text-primary')
        ui.space()
        ui.button('Tableau de bord', icon='arrow_back',
                  on_click=lambda: ui.navigate.to('/tableau-de-bord')).props('outline no-caps')

    with ui.card().classes('w-full max-w-3xl mx-auto mt-6 p-0 gap-0 rounded-2xl'):
        with ui.row().classes('w-full items-center gap-3 p-4 bg-blue-50'):
            ui.icon('smart_toy', size='36px', color='primary')
            with ui.column().classes('gap-0'):
                ui.label('Assistant IA MEDORA').classes('text-xl font-bold')
                ui.label('Décrivez vos symptômes, je vous oriente vers le bon médecin.') \
                    .classes('text-sm text-gray-600')

        zone = ui.scroll_area().classes('w-full h-[55vh]')
        with zone:
            messages = ui.column().classes('w-full p-2 gap-2')
        with messages:
            ui.chat_message("Bonjour 👋 Quels symptômes ressentez-vous ?", name='Assistant 🤖')

        with ui.row().classes('w-full items-center gap-2 p-3 border-t no-wrap'):
            question = ui.input(placeholder='Ex : j’ai mal à la gorge depuis 3 jours...') \
                .props('outlined dense rounded').classes('flex-1')
            bouton = ui.button(icon='send').props('round unelevated')

        ui.label("⚠️ Cet assistant ne remplace pas un médecin. En cas d'urgence, appelez le 15 ou le 141.") \
            .classes('text-xs text-gray-500 p-3')

    async def envoyer():
        texte = (question.value or '').strip()
        if not texte:
            return
        question.value = ''
        with messages:
            ui.chat_message(texte, name='Vous', sent=True)

        if URGENCE.search(texte):
            reponse = ("🚨 Ce que vous décrivez peut être une urgence. Appelez tout de suite le 15 "
                       "ou le 141, ou rendez-vous aux urgences les plus proches.")
        else:
            with messages:
                attente = ui.spinner('dots', size='lg')
            bouton.disable()
            try:
                chat = obtenir_chat(email)
                resultat = await run.io_bound(chat.send_message, texte)
                reponse = resultat.text
            except Exception as erreur:          # clé absente, pas d'internet...
                print('Erreur Gemini :', erreur)
                reponse = "Désolé, l'assistant n'est pas disponible pour le moment. Réessayez plus tard."
            finally:
                attente.delete()
                bouton.enable()

        with messages:
            ui.chat_message(reponse, name='Assistant 🤖')
        zone.scroll_to(percent=1)

    bouton.on_click(envoyer)
    question.on('keydown.enter', envoyer)