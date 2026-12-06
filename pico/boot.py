import usb_hid
import storage
import digitalio
import board
import supervisor

# Remplace le nom du fabricant et du produit affichés dans le gestionnaire de périphériques
supervisor.set_usb_identification(
    manufacturer="USB Optical Mouse",
    product="USB Optical Mouse"
)
# Bouton de secours sur GP7
btn = digitalio.DigitalInOut(board.GP7)
btn.direction = digitalio.Direction.INPUT
btn.pull = digitalio.Pull.UP

if btn.value:
    # GP7 non connecté = mode furtif
    storage.disable_usb_drive()
else:
    # GP7 relié à GND = mode normal, lecteur visible
    pass

usb_hid.enable((usb_hid.Device.KEYBOARD, usb_hid.Device.MOUSE, usb_hid.Device.CONSUMER_CONTROL))