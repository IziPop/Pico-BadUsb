# Pico BadUSB

BadUSB sur Raspberry Pi Pico W avec interface web de controle via WiFi AP.

## Structure

```
firmware/   - CircuitPython UF2 (mode HID)
pico/       - Fichiers a copier sur le CIRCUITPY
  code.py   - Code principal
  boot.py   - Configuration USB HID au boot (connecter GP7 au GND pour activer le mode USB storage)
  lib/      - Librairies (adafruit_hid, adafruit_httpserver, layout AZERTY belge)
interface.html - Interface web (version lisible)
```

## Installation

1. **Flasher le Pico** : maintenir BOOTSEL, brancher en USB, copier le `.uf2` depuis `firmware/`
2. **Copier les fichiers** : copier tout le contenu de `pico/` sur le lecteur `CIRCUITPY`
3. **Se connecter** : rejoindre le WiFi `Sender` puis ouvrir l'IP affichee dans la console

## Scripts

Les scripts PowerShell executes par le Pico sont dans un repo separe :
[IziPop/script](https://github.com/IziPop/script)

## Dependances

- CircuitPython 9.2.9
- adafruit_hid
- adafruit_httpserver
- Layout clavier : AZERTY belge (`keyboard_layout_win_be.py`)
