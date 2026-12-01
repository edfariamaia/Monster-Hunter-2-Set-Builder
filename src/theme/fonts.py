"""Fonts embedded in theme.css (SIL Open Font License, see fonts/OFL-*.txt)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import fonts
CINZEL = fonts(('Cinzel', '', 'cinzel', (400, 600, 700)))
FELL = fonts(('IM Fell English', '', 'im-fell-english', (400,)))
CAVEAT = ''
LIGHT_ONLY = 'color-scheme:light;'
