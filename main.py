"""Point d'entrée de MEDORA AI : python main.py"""
from nicegui import ui

# Importer chaque page suffit à l'enregistrer (@ui.page)
import pages.accueil          # noqa: F401  ->  /
import pages.connexion        # noqa: F401  ->  /login
import pages.inscription      # noqa: F401  ->  /inscription
import pages.tableau_de_bord  # noqa: F401  ->  /tableau-de-bord

ui.run(title='MEDORA AI', port=8081, storage_secret='medora-secret-2027')
