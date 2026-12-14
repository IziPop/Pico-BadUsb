# Pico BadUSB

BadUSB sur Raspberry Pi Pico W avec interface web de controle via WiFi.

![Pico W](https://izipop.github.io/assets/pico-w.png)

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
3. **Se connecter** : rejoindre le WiFi `Sender` puis ouvrir `http://192.168.4.1:5000`

## Fonctionnalites

- **Controles** : raccourcis clavier (Win+R, Task Manager, Lock, etc.), souris, volume
- **Scripts** : pranks PowerShell (Blue Screen, Fake Desktop, Rotate, Swap Click, Hide Cursor)
- **Hotkeys** : raccourcis clavier globaux persistants (Ctrl+Alt+H/J/K/L/P/N)
- **Automation** : Mouse Jiggle

## Demo

![Demo](https://izipop.github.io/assets/pico-demo.gif)

## Scripts

Les scripts PowerShell executes par le Pico sont dans un repo separe :
[IziPop/scripts](https://github.com/IziPop/scripts)

## Dependances

- CircuitPython 9.2.9
- adafruit_hid
- adafruit_httpserver
- Layout clavier : AZERTY belge (`keyboard_layout_win_be.py`)
