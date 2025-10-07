# toggle.py
# Programme : DEL qui change d'état à chaque appui sur un bouton
# Objectif :
#   - La DEL commence éteinte.
#   - Chaque pression complète (appui + relâchement) du bouton inverse son état.
#   - Le code inclut une gestion simple du rebond par délai logiciel.

from machine import Pin
import time

# Configuration des broches
led = Pin(18, Pin.OUT)          # DEL connectée à GPIO18
button = Pin(22, Pin.IN, Pin.PULL_DOWN)  # Bouton sur GPIO22 avec résistance pull-down

# État initial
led_state = False               # DEL éteinte au départ
button_previous = 0             # État précédent du bouton

while True:
    button_current = button.value()   # Lecture de l'état du bouton (0 ou 1)

    # Détection du front montant : transition de 0 -> 1
    if button_current == 1 and button_previous == 0:
        led_state = not led_state     # Inverser l'état de la DEL
        if led_state:
            led.on()
        else:
            led.off()
        time.sleep(0.2)               # Délai anti-rebond (200 ms)

    button_previous = button_current  # Mise à jour de l'état précédent