# MEDORA AI

Application web de gestion médicale intelligente (projet de fin d'études), en Python avec NiceGUI.

## Lancer le projet

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Puis ouvrir http://localhost:8081

## Organisation

```text
main.py                  lance l'application
donnees.py               comptes, patients, espaces (en mémoire)
style.py                 couleurs communes
pages/accueil.py         /                  choix de l'espace
pages/connexion.py       /login             connexion
pages/inscription.py     /inscription       inscription patient
pages/tableau_de_bord.py /tableau-de-bord   espace après connexion
```
