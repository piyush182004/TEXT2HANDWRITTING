"""
Configuration settings for the handwriting generator
"""
import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).parent
FONTS_DIR = BASE_DIR / "fonts"
TEMPLATES_DIR = BASE_DIR / "templates"
OUTPUT_DIR = BASE_DIR / "output"

# Create directories if they don't exist
FONTS_DIR.mkdir(exist_ok=True)
TEMPLATES_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Page settings (A4 size at 300 DPI)
PAGE_WIDTH = 2480  # pixels
PAGE_HEIGHT = 3508  # pixels
DPI = 300

# Default margins (in pixels) - Optimized for maximum text fit with safe print area
DEFAULT_MARGIN_LEFT = 220
DEFAULT_MARGIN_RIGHT = 220
DEFAULT_MARGIN_TOP = 280
DEFAULT_MARGIN_BOTTOM = 220

# Line settings
DEFAULT_LINE_SPACING = 95  # pixels between lines (increased for natural spacing)
RULED_LINE_COLOR = (200, 220, 255)  # Light blue for ruled lines
RULED_LINE_WIDTH = 2

# Handwriting styles with enhanced natural variations
HANDWRITING_STYLES = {
    "Style 1 - Casual Script": {
        "font_file": "style1.ttf",
        "description": "Casual, friendly handwriting",
        "slant": 0.06,
        "variation": 0.05,
        "baseline_wave": 2.5,
        "size_variation": 0.12,
        "pressure": 0.3
    },
    "Style 2 - Neat Print": {
        "font_file": "style2.ttf",
        "description": "Clear, neat handwriting",
        "slant": 0.03,
        "variation": 0.03,
        "baseline_wave": 1.2,
        "size_variation": 0.08,
        "pressure": 0.2
    },
    "Style 3 - Elegant Cursive": {
        "font_file": "style3.ttf",
        "description": "Flowing cursive style",
        "slant": 0.10,
        "variation": 0.06,
        "baseline_wave": 2.0,
        "size_variation": 0.10,
        "pressure": 0.4
    },
    "Style 4 - Student Notes": {
        "font_file": "style4.ttf",
        "description": "Quick note-taking style",
        "slant": 0.05,
        "variation": 0.07,
        "baseline_wave": 3.0,
        "size_variation": 0.14,
        "pressure": 0.3
    },
    "Style 5 - Professional": {
        "font_file": "style5.ttf",
        "description": "Professional, readable handwriting",
        "slant": 0.02,
        "variation": 0.03,
        "baseline_wave": 1.0,
        "size_variation": 0.06,
        "pressure": 0.2
    },
    "Style 6 - Messy/Ugly": {
        "font_file": "style6.ttf",
        "description": "Messy, irregular handwriting (ugly style)",
        "slant": 0.15,
        "variation": 0.18,
        "baseline_wave": 5.5,
        "size_variation": 0.25,
        "spacing_chaos": 0.35,
        "pressure": 0.5
    },
    "Style 7 - Childlike": {
        "font_file": "style7.ttf",
        "description": "Innocent, childish writing",
        "slant": 0.08,
        "variation": 0.15,
        "baseline_wave": 4.5,
        "size_variation": 0.22,
        "pressure": 0.4
    },
    "Style 8 - Bold & Heavy": {
        "font_file": "style8.ttf",
        "description": "Bold, thick strokes",
        "slant": 0.05,
        "variation": 0.08,
        "baseline_wave": 2.5,
        "size_variation": 0.12,
        "pressure": 1.5
    },
    "Style 9 - Shaky/Nervous": {
        "font_file": "style9.ttf",
        "description": "Trembling, uncertain hand",
        "slant": 0.09,
        "variation": 0.14,
        "baseline_wave": 4.0,
        "size_variation": 0.16,
        "tremor": 0.12,
        "pressure": 0.3
    }
}

# Font download URLs (Google Fonts alternatives)
FALLBACK_FONTS = [
    "Caveat",           # Casual script
    "Dancing Script",   # Elegant cursive
    "Indie Flower",     # Casual handwriting
    "Kalam",            # Informal handwriting
    "Permanent Marker", # Bold/heavy
    "Patrick Hand",     # Neat print
    "Shadows Into Light",  # Quick notes
    "Covered By Your Grace",  # Messy/casual
    "Architects Daughter"    # Childlike
]

# Export settings
DEFAULT_EXPORT_FORMAT = "PNG"
EXPORT_QUALITY = 95  # For JPEG
PNG_COMPRESSION = 9
