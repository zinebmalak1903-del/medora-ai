"""Style commun à toutes les pages."""
from nicegui import ui


def style_general():
    ui.colors(primary='#1565c0')
    ui.query('body').style('background: linear-gradient(180deg, #f4f8fc 0%, #e3eefb 100%)')
