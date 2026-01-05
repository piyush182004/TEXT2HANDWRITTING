"""
Utility functions for the handwriting generator
"""
import os
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import requests
from io import BytesIO


def add_natural_variation(x, y, variation_amount=2):
    """
    Add natural variation to text position to simulate handwriting
    
    Args:
        x, y: Original coordinates
        variation_amount: Amount of random variation in pixels
    
    Returns:
        Modified x, y coordinates
    """
    x_var = random.uniform(-variation_amount, variation_amount)
    y_var = random.uniform(-variation_amount, variation_amount)
    return x + x_var, y + y_var


def add_ink_variation(image, intensity=0.05):
    """
    Add slight ink intensity variation to simulate pen pressure
    
    Args:
        image: PIL Image
        intensity: Variation intensity (0-1)
    
    Returns:
        Modified PIL Image
    """
    img_array = np.array(image)
    
    # Add subtle noise to simulate ink variation
    noise = np.random.normal(0, intensity * 10, img_array.shape)
    img_array = np.clip(img_array + noise, 0, 255).astype(np.uint8)
    
    return Image.fromarray(img_array)


def download_google_font(font_name, output_path):
    """
    Download a Google Font (fallback option)
    
    Args:
        font_name: Name of the Google Font
        output_path: Where to save the font file
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # This is a simplified version - in production, use Google Fonts API
        print(f"Attempting to download {font_name}...")
        # For now, we'll use system fonts as fallback
        return False
    except Exception as e:
        print(f"Error downloading font: {e}")
        return False


def get_system_handwriting_fonts():
    """
    Get available handwriting-style fonts from the system
    
    Returns:
        List of font paths
    """
    common_handwriting_fonts = [
        "segoepr.ttf",  # Segoe Print (Windows)
        "comic.ttf",    # Comic Sans (not ideal but available)
        "HTOWERT.TTF",  # Harrington
    ]
    
    system_fonts_paths = [
        "C:/Windows/Fonts/",
        "/usr/share/fonts/",
        "/System/Library/Fonts/"
    ]
    
    found_fonts = []
    for font_dir in system_fonts_paths:
        if os.path.exists(font_dir):
            for font in common_handwriting_fonts:
                font_path = os.path.join(font_dir, font)
                if os.path.exists(font_path):
                    found_fonts.append(font_path)
    
    return found_fonts


def create_placeholder_font(size=40):
    """
    Create a placeholder font when custom fonts are not available
    
    Args:
        size: Font size
    
    Returns:
        PIL ImageFont object
    """
    try:
        # Try to load a system font that looks handwritten
        system_fonts = get_system_handwriting_fonts()
        if system_fonts:
            return ImageFont.truetype(system_fonts[0], size)
        else:
            # Fall back to default font
            return ImageFont.load_default()
    except Exception:
        return ImageFont.load_default()


def text_wrap(text, font, max_width):
    """
    Wrap text to fit within a given width while preserving paragraph breaks
    
    Args:
        text: Text to wrap
        font: PIL ImageFont object
        max_width: Maximum width in pixels
    
    Returns:
        List of wrapped text lines (empty strings represent line breaks)
    """
    lines = []
    
    # Add minimal safety margin (4% reduction for character spacing variations)
    # This ensures maximum text fits while preventing cutoff
    safe_width = int(max_width * 0.96)
    
    # Split by newlines first to preserve paragraph breaks
    paragraphs = text.split('\n')
    
    for para_idx, paragraph in enumerate(paragraphs):
        # Skip empty paragraphs but add empty line to preserve spacing
        if not paragraph.strip():
            lines.append('')
            continue
        
        words = paragraph.split()
        
        if not words:
            lines.append('')
            continue
        
        current_line = words[0]
        
        for word in words[1:]:
            test_line = current_line + " " + word
            try:
                bbox = font.getbbox(test_line)
                width = bbox[2] - bbox[0]
            except:
                # Fallback estimation
                width = len(test_line) * 20
            
            if width <= safe_width:
                current_line = test_line
            else:
                # Current line is full, save it and start new line
                lines.append(current_line)
                current_line = word
        
        # Add the last line of this paragraph
        if current_line:
            lines.append(current_line)
    
    return lines


def calculate_pages_needed(text, font, max_width, max_height, line_spacing):
    """
    Calculate how many pages are needed for the given text
    
    Args:
        text: Input text
        font: PIL ImageFont object
        max_width: Maximum width per line
        max_height: Maximum height per page
        line_spacing: Space between lines
    
    Returns:
        Number of pages needed
    """
    lines = text_wrap(text, font, max_width)
    lines_per_page = max_height // line_spacing
    
    if lines_per_page == 0:
        lines_per_page = 1
    
    total_pages = (len(lines) + lines_per_page - 1) // lines_per_page
    return max(1, total_pages)


def create_sample_font_files():
    """
    Create information about using handwriting fonts
    """
    info = """
    To get the best handwriting fonts:
    
    1. Download free handwriting fonts from:
       - DaFont.com (handwriting category)
       - Google Fonts (handwriting fonts)
       - 1001fonts.com
    
    2. Recommended fonts:
       - Caveat
       - Dancing Script
       - Indie Flower
       - Kalam
       - Patrick Hand
       - Shadows Into Light
       - Reenie Beanie
    
    3. Place .ttf or .otf files in the 'fonts' folder
    4. Rename them as style1.ttf, style2.ttf, etc.
    """
    return info
