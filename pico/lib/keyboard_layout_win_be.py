# SPDX-FileCopyrightText: 2021 Neradoc, adapted for Belgian AZERTY
# SPDX-License-Identifier: MIT

__version__ = '0.0.1'

from adafruit_hid.keyboard_layout_base import KeyboardLayoutBase
class KeyboardLayout(KeyboardLayoutBase):
    ASCII_TO_KEYCODE = (
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x2a'  # BACKSPACE
        b'\x2b'  # '\t'
        b'\x28'  # '\n'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x29'  # ESC
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x00'
        b'\x2c'  # ' '
        b'\x25'  # '!'  BE: key 8 unshifted
        b'\x20'  # '"'  key 3 unshifted
        b'\x20'  # '#'  AltGr + key 3
        b'\x30'  # '$'  AD12 unshifted
        b'\xb4'  # '%'  Shift + AC11 (ù)
        b'\x1e'  # '&'  key 1 unshifted
        b'\x21'  # "'"  key 4 unshifted
        b'\x22'  # '('  key 5 unshifted
        b'\x2d'  # ')'  AE11 unshifted
        b'\xb0'  # '*'  Shift + AD12 ($)
        b'\xb8'  # '+'  Shift + AB10 (=)
        b'\x10'  # ','  AB07 unshifted
        b'\x2e'  # '-'  AE12 unshifted
        b'\xb6'  # '.'  Shift + AB08 (;)
        b'\xb7'  # '/'  Shift + AB09 (:)
        b'\xa7'  # '0'  Shift + key 0
        b'\x9e'  # '1'  Shift + key 1
        b'\x9f'  # '2'  Shift + key 2
        b'\xa0'  # '3'  Shift + key 3
        b'\xa1'  # '4'  Shift + key 4
        b'\xa2'  # '5'  Shift + key 5
        b'\xa3'  # '6'  Shift + key 6
        b'\xa4'  # '7'  Shift + key 7
        b'\xa5'  # '8'  Shift + key 8
        b'\xa6'  # '9'  Shift + key 9
        b'\x37'  # ':'  AB09 unshifted
        b'\x36'  # ';'  AB08 unshifted
        b'\x64'  # '<'  LSGT unshifted
        b'\x38'  # '='  AB10 unshifted
        b'\xe4'  # '>'  Shift + LSGT
        b'\x90'  # '?'  Shift + AB07 (,)
        b'\x1f'  # '@'  AltGr + key 2
        b'\x94'  # 'A'
        b'\x85'  # 'B'
        b'\x86'  # 'C'
        b'\x87'  # 'D'
        b'\x88'  # 'E'
        b'\x89'  # 'F'
        b'\x8a'  # 'G'
        b'\x8b'  # 'H'
        b'\x8c'  # 'I'
        b'\x8d'  # 'J'
        b'\x8e'  # 'K'
        b'\x8f'  # 'L'
        b'\xb3'  # 'M'
        b'\x91'  # 'N'
        b'\x92'  # 'O'
        b'\x93'  # 'P'
        b'\x84'  # 'Q'
        b'\x95'  # 'R'
        b'\x96'  # 'S'
        b'\x97'  # 'T'
        b'\x98'  # 'U'
        b'\x99'  # 'V'
        b'\x9d'  # 'W'
        b'\x9b'  # 'X'
        b'\x9c'  # 'Y'
        b'\x9a'  # 'Z'
        b'\x2f'  # '['  AltGr + AD11 (^)
        b'\x64'  # '\\' AltGr + LSGT (<)
        b'\x30'  # ']'  AltGr + AD12 ($)
        b'\x23'  # '^'  AltGr + key 6
        b'\xae'  # '_'  Shift + AE12 (-)
        b'\x00'  # '`'  (not directly available)
        b'\x14'  # 'a'
        b'\x05'  # 'b'
        b'\x06'  # 'c'
        b'\x07'  # 'd'
        b'\x08'  # 'e'
        b'\x09'  # 'f'
        b'\x0a'  # 'g'
        b'\x0b'  # 'h'
        b'\x0c'  # 'i'
        b'\x0d'  # 'j'
        b'\x0e'  # 'k'
        b'\x0f'  # 'l'
        b'\x33'  # 'm'
        b'\x11'  # 'n'
        b'\x12'  # 'o'
        b'\x13'  # 'p'
        b'\x04'  # 'q'
        b'\x15'  # 'r'
        b'\x16'  # 's'
        b'\x17'  # 't'
        b'\x18'  # 'u'
        b'\x19'  # 'v'
        b'\x1d'  # 'w'
        b'\x1b'  # 'x'
        b'\x1c'  # 'y'
        b'\x1a'  # 'z'
        b'\x26'  # '{'  AltGr + key 9
        b'\x1e'  # '|'  AltGr + key 1
        b'\x27'  # '}'  AltGr + key 0
        b'\x00'  # '~'  (dead key)
        b'\x00'
    )
    NEED_ALTGR = '#@[\\]^{|}€'
    HIGHER_ASCII = {
        0xe9: 0x1f,  # 'é'
        0xe8: 0x24,  # 'è'
        0xe7: 0x26,  # 'ç'
        0xe0: 0x27,  # 'à'
        0xb0: 0xad,  # '°'
        0x20ac: 0x08,  # '€'
        0xa3: 0xb1,  # '£'  BE: Shift + BKSL (µ)
        0xf9: 0x34,  # 'ù'
        0xb2: 0x35,  # '²'
        0xb5: 0x31,  # 'µ'  BE: BKSL unshifted
        0xa7: 0x23,  # '§'  BE: key 6 unshifted
    }
    COMBINED_KEYS = {
        0xe2: 0x2f61,  # 'â'
        0xea: 0x2f65,  # 'ê'
        0xee: 0x2f69,  # 'î'
        0xf4: 0x2f6f,  # 'ô'
        0xfb: 0x2f75,  # 'û'
        0xc2: 0x2f41,  # 'Â'
        0xca: 0x2f45,  # 'Ê'
        0xce: 0x2f49,  # 'Î'
        0xd4: 0x2f4f,  # 'Ô'
        0xdb: 0x2f55,  # 'Û'
        0xe4: 0x3061,  # 'ä'  dead_diaeresis (Shift+AD11) + a
        0xeb: 0x3065,  # 'ë'
        0xef: 0x3069,  # 'ï'
        0xf6: 0x306f,  # 'ö'
        0xfc: 0x3075,  # 'ü'
        0xc4: 0x3041,  # 'Ä'
        0xcb: 0x3045,  # 'Ë'
        0xcf: 0x3049,  # 'Ï'
        0xd6: 0x304f,  # 'Ö'
        0xdc: 0x3055,  # 'Ü'
    }
