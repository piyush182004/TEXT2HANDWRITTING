"""
Font-based handwriting generator using Pillow and custom fonts
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

import config
from src.utils import (
    add_natural_variation, 
    text_wrap, 
    create_placeholder_font,
    get_system_handwriting_fonts
)
from src.page_templates import PageTemplate
from src.font_manager import FontManager, GOOGLE_FONTS


class FontBasedGenerator:
    """Generate handwriting using custom fonts with natural variations"""
    
    # Class-level font manager (shared across instances)
    _font_manager = None
    
    def __init__(self, style_name="Style 1 - Casual Script"):
        self.style_name = style_name
        self.style_config = config.HANDWRITING_STYLES.get(
            style_name, 
            list(config.HANDWRITING_STYLES.values())[0]
        )
        self.font = None
        
        # Initialize font manager if not done
        if FontBasedGenerator._font_manager is None:
            FontBasedGenerator._font_manager = FontManager(config.FONTS_DIR)
        
        self.load_font()
    
    def load_font(self, size=50):
        """
        Load the handwriting font - tries multiple sources
        
        Args:
            size: Font size in pixels
        """
        font_file_name = self.style_config["font_file"]
        style_key = font_file_name.replace(".ttf", "")  # e.g., "style1"
        
        # Method 1: Try to get font via FontManager (auto-downloads if needed)
        font_path = FontBasedGenerator._font_manager.get_font_path(style_key)
        
        if font_path and os.path.exists(font_path):
            try:
                self.font = ImageFont.truetype(font_path, size)
                font_info = FontBasedGenerator._font_manager.get_font_info(style_key)
                font_name = font_info.get("name", style_key)
                print(f"✓ Loaded font: {font_name} ({style_key})")
                return
            except Exception as e:
                print(f"Error loading {font_path}: {e}")
        
        # Method 2: Check if file exists in fonts dir directly
        direct_path = config.FONTS_DIR / font_file_name
        if direct_path.exists():
            try:
                self.font = ImageFont.truetype(str(direct_path), size)
                print(f"✓ Loaded custom font: {font_file_name}")
                return
            except Exception as e:
                print(f"Error loading {direct_path}: {e}")
        
        # Method 3: Use style-specific system fonts as fallback
        system_font = self._get_style_specific_system_font(style_key)
        if system_font:
            try:
                self.font = ImageFont.truetype(system_font, size)
                print(f"✓ Using system font: {os.path.basename(system_font)}")
                return
            except:
                pass
        
        # Method 4: Ultimate fallback
        self.font = create_placeholder_font(size)
        print(f"⚠ Using default font - run download_fonts() for better results")
    
    def _get_style_specific_system_font(self, style_key):
        """
        Get a system font that matches the style character
        Different styles get different system fonts
        """
        windows_fonts_dir = "C:/Windows/Fonts/"
        
        # Map styles to different system fonts for variety
        style_font_map = {
            "style1": ["segoepr.ttf", "comic.ttf"],           # Casual - Segoe Print
            "style2": ["calibri.ttf", "arial.ttf"],           # Neat - Calibri
            "style3": ["segoesc.ttf", "gabriola.ttf"],        # Cursive - Segoe Script
            "style4": ["segoeuil.ttf", "trebuc.ttf"],         # Notes - Light fonts
            "style5": ["georgia.ttf", "times.ttf"],           # Professional
            "style6": ["comic.ttf", "segoepr.ttf"],           # Messy - Comic Sans
            "style7": ["comici.ttf", "segoeuii.ttf"],         # Childlike - Italic variants
            "style8": ["impact.ttf", "arialbd.ttf"],          # Bold - Impact
            "style9": ["segoesc.ttf", "segoepr.ttf"],         # Shaky
            "style10": ["segoepri.ttf", "comici.ttf"],        # Rushed - Italic
        }
        
        fonts_to_try = style_font_map.get(style_key, ["segoepr.ttf"])
        
        for font_name in fonts_to_try:
            font_path = windows_fonts_dir + font_name
            if os.path.exists(font_path):
                return font_path
        
        return None
    
    def generate(self, 
                 text, 
                 page_type="ruled",
                 font_size=50,
                 line_spacing=None,
                 margin_left=None,
                 margin_right=None,
                 margin_top=None,
                 margin_bottom=None,
                 ink_color=(0, 51, 153),  # Deep blue ink - realistic pen color
                 add_variation=True,
                 name="",
                 date="",
                 subject=""):
        """
        Generate handwritten text on page(s)
        
        Args:
            text: Input text to convert
            page_type: "blank", "ruled", "college", "wide", "dotted", "graph"
            font_size: Size of the font
            line_spacing: Space between lines (None for auto)
            margin_left/right/top/bottom: Page margins
            ink_color: RGB tuple for text color
            add_variation: Whether to add natural handwriting variation
            name, date, subject: Header information
        
        Returns:
            List of PIL Images (one per page)
        """
        # Set margins
        margin_left = margin_left or config.DEFAULT_MARGIN_LEFT
        margin_right = margin_right or config.DEFAULT_MARGIN_RIGHT
        margin_top = margin_top or config.DEFAULT_MARGIN_TOP
        margin_bottom = margin_bottom or config.DEFAULT_MARGIN_BOTTOM
        
        # Adjust top margin if header is present
        header_space = 0
        if name or date or subject:
            header_space = 150
            margin_top += header_space
        
        # Load font with specified size
        self.load_font(font_size)
        
        # Calculate line spacing
        if line_spacing is None:
            if page_type == "college":
                line_spacing = 60
            elif page_type == "wide":
                line_spacing = 100
            else:
                line_spacing = config.DEFAULT_LINE_SPACING
        
        # Create page template
        template = PageTemplate()
        
        # Wrap text
        max_width = config.PAGE_WIDTH - margin_left - margin_right
        lines = text_wrap(text, self.font, max_width)
        
        # Calculate lines per page
        usable_height = config.PAGE_HEIGHT - margin_top - margin_bottom
        lines_per_page = max(1, int(usable_height / line_spacing))
        
        # Split into pages
        pages = []
        page_lines = [lines[i:i+lines_per_page] for i in range(0, len(lines), lines_per_page)]
        
        for page_num, page_text_lines in enumerate(page_lines):
            # Create page background
            if page_type == "blank":
                page_img = template.create_blank_page()
            elif page_type == "ruled":
                page_img = template.create_ruled_page(line_spacing=line_spacing)
            elif page_type == "college":
                page_img = template.create_college_ruled_page()
            elif page_type == "wide":
                page_img = template.create_wide_ruled_page()
            elif page_type == "dotted":
                page_img = template.create_dotted_page()
            elif page_type == "graph":
                page_img = template.create_graph_page()
            else:
                page_img = template.create_blank_page()
            
            # Add header to first page
            if page_num == 0 and (name or date or subject):
                page_img = template.add_header(page_img, name, date, subject)
            
            # Draw text
            draw = ImageDraw.Draw(page_img)
            
            y = margin_top
            for line_idx, line in enumerate(page_text_lines):
                # Handle empty lines (paragraph breaks)
                if not line or line.strip() == '':
                    y += line_spacing  # Add blank line spacing
                    continue
                
                x = margin_left
                
                if add_variation:
                    # Get style-specific variation parameters
                    variation = self.style_config.get("variation", 0.03)
                    baseline_wave = self.style_config.get("baseline_wave", 2.0)
                    size_variation = self.style_config.get("size_variation", 0.08)
                    spacing_chaos = self.style_config.get("spacing_chaos", 0.0)
                    
                    # Add baseline wave (natural line drift)
                    import math
                    wave_offset = math.sin(line_idx * 0.5) * baseline_wave
                    
                    # Add random vertical jitter
                    y_jitter = random.uniform(-variation * 50, variation * 50)
                    
                    # Apply all vertical variations
                    current_y = y + wave_offset + y_jitter
                    
                    # Character-by-character rendering for more variation
                    for char_idx, char in enumerate(line):
                        if char == ' ':
                            # Natural space width optimized for fitting
                            space_width = font_size * 0.40 + random.uniform(-2, 6)
                            if spacing_chaos > 0:
                                space_width += random.uniform(-spacing_chaos * 25, spacing_chaos * 25)
                            x += space_width
                            continue
                        
                        # Per-character variations (more natural movement)
                        char_x_offset = random.uniform(-variation * 40, variation * 40)
                        char_y_offset = random.uniform(-variation * 25, variation * 25)
                        
                        # Slight slant variation
                        slant = self.style_config.get("slant", 0.02)
                        slant_offset = random.uniform(-slant * 60, slant * 60)
                        
                        # Character size variation (more frequent for natural look)
                        if random.random() < 0.5:  # 50% chance to vary size
                            char_size = int(font_size * (1 + random.uniform(-size_variation * 1.2, size_variation * 1.2)))
                            try:
                                char_font = ImageFont.truetype(str(config.FONTS_DIR / self.style_config["font_file"]), char_size)
                            except:
                                char_font = self.font
                        else:
                            char_font = self.font
                        
                        # Ink color variation (subtle pressure effect)
                        pressure_variation = self.style_config.get("pressure", 0)
                        if pressure_variation and random.random() < 0.4:
                            # Slightly lighter or darker strokes
                            color_shift = int(random.uniform(-15, 10))
                            varied_color = tuple(max(0, min(255, c + color_shift)) for c in ink_color)
                        else:
                            varied_color = ink_color
                        
                        # Draw character
                        char_pos = (int(x + char_x_offset + slant_offset), int(current_y + char_y_offset))
                        draw.text(char_pos, char, fill=varied_color, font=char_font)
                        
                        # Calculate character width for next position
                        try:
                            bbox = char_font.getbbox(char)
                            char_width = bbox[2] - bbox[0]
                        except:
                            char_width = font_size * 0.6
                        
                        # Variable letter spacing (optimized for fitting)
                        base_spacing = 1.08  # Reduced base spacing for better fit
                        spacing_var = base_spacing + random.uniform(-0.08, 0.12)
                        if spacing_chaos > 0:
                            spacing_var += random.uniform(-spacing_chaos * 0.8, spacing_chaos * 0.8)
                        
                        # Add extra micro-spacing for realism
                        micro_spacing = random.uniform(0, 2)
                        
                        x += (char_width * spacing_var) + micro_spacing
                else:
                    # Standard rendering without variation
                    draw.text((x, y), line, fill=ink_color, font=self.font)
                
                y += line_spacing
            
            pages.append(page_img)
        
        return pages
    
    def save_pages(self, pages, output_prefix="output"):
        """
        Save generated pages to files
        
        Args:
            pages: List of PIL Images
            output_prefix: Prefix for output files
        
        Returns:
            List of saved file paths
        """
        saved_files = []
        
        for i, page in enumerate(pages):
            filename = f"{output_prefix}_page_{i+1}.png"
            filepath = config.OUTPUT_DIR / filename
            
            page.save(filepath, "PNG", quality=config.EXPORT_QUALITY)
            saved_files.append(filepath)
            print(f"✓ Saved: {filepath}")
        
        return saved_files
    
    def preview(self, pages, max_size=(800, 1130)):
        """
        Create preview images (scaled down for display)
        
        Args:
            pages: List of PIL Images
            max_size: Maximum size for preview
        
        Returns:
            List of scaled PIL Images
        """
        previews = []
        for page in pages:
            preview = page.copy()
            preview.thumbnail(max_size, Image.Resampling.LANCZOS)
            previews.append(preview)
        
        return previews
