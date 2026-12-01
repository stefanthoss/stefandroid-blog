"""Production settings: same build, absolute URLs and a clean output directory."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pelicanconf import *

SITEURL = "https://blog.stefandroid.com"
DELETE_OUTPUT_DIRECTORY = True
CANONIC_URLS = True
