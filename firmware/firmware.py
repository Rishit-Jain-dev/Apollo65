import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers

keyboard = KMKKeyboard()
keyboard.modules.append(Layers())

keyboard.row_pins = (board.GP0, board.GP1, board.GP2, board.GP3, board.GP4)
keyboard.col_pins = (board.GP5, board.GP6, board.GP7, board.GP8, board.GP9,
                     board.GP10, board.GP11, board.GP12, board.GP13, board.GP14,
                     board.GP15, board.GP16, board.GP17, board.GP18, board.GP19,
                     board. GP20)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

FN = KC.MO(1)
XX = KC.NO
__ = KC.TRNS

keyboard.keymap = [
    [
        KC.ESC,  KC.N1, KC.N2, KC.N3, KC.N4, KC.N5, KC.N6, KC.N7, KC.N8, KC.N9, KC.N0, KC.MINS, KC.EQL,  KC.BSPC, XX,      KC.GRV,
        KC.TAB,  KC.Q,  KC.W,  KC.E,  KC.R,  KC.T,  KC.Y,  KC.U,  KC.I,  KC.O,  KC.P,  KC.LBRC, KC.RBRC, KC.BSLS, XX,      KC.PGUP,
        KC.CAPS, KC.A,  KC.S,  KC.D,  KC.F,  KC.G,  KC.H,  KC.J,  KC.K,  KC.L,  KC.SCLN, KC.QUOT, XX,    KC.ENT,  XX,      KC.PGDN,
        KC.LSFT, XX,    KC.Z,  KC.X,  KC.C,  KC.V,  KC.B,  KC.N,  KC. M,  KC.COMM, KC.DOT, KC.SLSH, KC.RSFT, XX,   KC.UP,   KC.DEL,
        KC.LCTL, KC. LGUI, KC.LALT, XX, XX, XX, KC.SPC, XX, XX, XX, KC.RALT, FN, KC.RCTL, KC.LEFT, KC.DOWN, KC.RGHT,
    ],
    [
        __,  KC.F1, KC.F2, KC.F3, KC.F4, KC.F5, KC.F6, KC.F7, KC.F8, KC.F9, KC.F10, KC.F11, KC.F12, KC.DEL, XX, __,
        __,  __, __, __, __, __, __, __, __, __, KC.PSCR, __, __, __, XX, KC.HOME,
        __,  __, __, __, __, __, __, __, __, __, __, __, XX, __, XX, KC.END,
        __,  XX, __, __, __, __, __, __, __, __, __, __, __, XX, KC.VOLU, __,
        __,  __, __, XX, XX, XX, KC.MUTE, XX, XX, XX, __, __, __, KC.MPRV, KC.VOLD, KC.MNXT,
    ],
]

if __name__ == '__main__':
    keyboard.go()