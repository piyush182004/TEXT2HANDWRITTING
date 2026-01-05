"""
Font Manager - Automatically downloads and manages handwriting fonts
Uses Google Fonts API to get diverse handwriting styles
"""
import os
import requests
import zipfile
from pathlib import Path
from io import BytesIO
import shutil

# Google Fonts direct download URLs (these are direct .ttf links)
# Each style maps to a distinctly different handwriting font
GOOGLE_FONTS = {
    "style1": {
        "name": "Caveat",
        "url": "https://github.com/google/fonts/raw/main/ofl/caveat/Caveat%5Bwght%5D.ttf",
        "backup_url": "https://fonts.google.com/download?family=Caveat",
        "description": "Casual Script"
    },
    "style2": {
        "name": "PatrickHand",
        "url": "https://github.com/google/fonts/raw/main/ofl/patrickhand/PatrickHand-Regular.ttf",
        "backup_url": "https://fonts.google.com/download?family=Patrick%20Hand",
        "description": "Neat Print"
    },
    "style3": {
        "name": "DancingScript",
        "url": "https://github.com/google/fonts/raw/main/ofl/dancingscript/DancingScript%5Bwght%5D.ttf",
        "backup_url": "https://fonts.google.com/download?family=Dancing%20Script",
        "description": "Elegant Cursive"
    },
    "style4": {
        "name": "ShadowsIntoLight",
        "url": "https://github.com/google/fonts/raw/main/ofl/shadowsintolight/ShadowsIntoLight.ttf",
        "backup_url": "https://fonts.google.com/download?family=Shadows%20Into%20Light",
        "description": "Student Notes"
    },
    "style5": {
        "name": "Handlee",
        "url": "https://github.com/google/fonts/raw/main/ofl/handlee/Handlee-Regular.ttf",
        "backup_url": "https://fonts.google.com/download?family=Handlee",
        "description": "Professional"
    },
    "style6": {
        "name": "CoveredByYourGrace",
        "url": "https://github.com/google/fonts/raw/main/ofl/coveredbyyourgrace/CoveredByYourGrace.ttf",
        "backup_url": "https://fonts.google.com/download?family=Covered%20By%20Your%20Grace",
        "description": "Messy/Ugly"
    },
    "style7": {
        "name": "ArchitectsDaughter",
        "url": "https://github.com/google/fonts/raw/main/ofl/architectsdaughter/ArchitectsDaughter-Regular.ttf",
        "backup_url": "https://fonts.google.com/download?family=Architects%20Daughter",
        "description": "Childlike"
    },
    "style8": {
        "name": "PermanentMarker",
        "url": "https://github.com/google/fonts/raw/main/apache/permanentmarker/PermanentMarker-Regular.ttf",
        "backup_url": "https://fonts.google.com/download?family=Permanent%20Marker",
        "description": "Bold & Heavy"
    },
    "style9": {
        "name": "GiveYouGlory",
        "url": "https://github.com/google/fonts/raw/main/ofl/giveyouglory/GiveYouGlory.ttf",
        "backup_url": "https://fonts.google.com/download?family=Give%20You%20Glory",
        "description": "Shaky/Nervous"
    }
}


class FontManager:
    """Manages font downloading and caching"""
    
    def __init__(self, fonts_dir):
        self.fonts_dir = Path(fonts_dir)
        self.fonts_dir.mkdir(exist_ok=True)
        self._font_cache = {}
    
    def get_font_path(self, style_key):
        """
        Get font path for a style, downloading if necessary
        
        Args:
            style_key: e.g., "style1", "style2", etc.
        
        Returns:
            Path to the font file or None
        """
        # Check if already cached
        if style_key in self._font_cache:
            return self._font_cache[style_key]
        
        # Check if font file exists
        font_file = self.fonts_dir / f"{style_key}.ttf"
        if font_file.exists():
            self._font_cache[style_key] = str(font_file)
            return str(font_file)
        
        # Try to download
        if style_key in GOOGLE_FONTS:
            success = self.download_font(style_key)
            if success and font_file.exists():
                self._font_cache[style_key] = str(font_file)
                return str(font_file)
        
        return None
    
    def download_font(self, style_key):
        """
        Download a font from Google Fonts
        
        Args:
            style_key: e.g., "style1", "style2", etc.
        
        Returns:
            True if successful
        """
        if style_key not in GOOGLE_FONTS:
            print(f"Unknown style: {style_key}")
            return False
        
        font_info = GOOGLE_FONTS[style_key]
        font_name = font_info["name"]
        url = font_info["url"]
        output_file = self.fonts_dir / f"{style_key}.ttf"
        
        print(f"Downloading {font_name} font...")
        
        try:
            # Try direct TTF download
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Check if it's a valid font file (starts with expected bytes)
            content = response.content
            
            # TTF files start with these bytes
            if content[:4] in [b'\x00\x01\x00\x00', b'OTTO', b'true', b'typ1']:
                with open(output_file, 'wb') as f:
                    f.write(content)
                print(f"Downloaded {font_name} -> {style_key}.ttf")
                return True
            
            # If it's a zip file, extract it
            if content[:2] == b'PK':
                return self._extract_from_zip(content, output_file, font_name)
            
            print(f"⚠ Downloaded file doesn't appear to be a font")
            return False
            
        except requests.exceptions.RequestException as e:
            print(f"Download failed: {e}")
            return self._try_backup_download(style_key)
    
    def _extract_from_zip(self, zip_content, output_file, font_name):
        """Extract TTF from a zip file"""
        try:
            with zipfile.ZipFile(BytesIO(zip_content)) as zf:
                # Find TTF files
                ttf_files = [f for f in zf.namelist() if f.endswith('.ttf')]
                
                if ttf_files:
                    # Get the first TTF (or one with Regular in name)
                    ttf_file = ttf_files[0]
                    for f in ttf_files:
                        if 'Regular' in f or 'regular' in f:
                            ttf_file = f
                            break
                    
                    with zf.open(ttf_file) as src:
                        with open(output_file, 'wb') as dst:
                            dst.write(src.read())
                    
                    print(f"Extracted {font_name} -> {output_file.name}")
                    return True
            return False
        except Exception as e:
            print(f"Zip extraction failed: {e}")
            return False
    
    def _try_backup_download(self, style_key):
        """Try backup download method"""
        font_info = GOOGLE_FONTS[style_key]
        backup_url = font_info.get("backup_url")
        
        if not backup_url:
            return False
        
        try:
            response = requests.get(backup_url, timeout=30)
            if response.status_code == 200:
                output_file = self.fonts_dir / f"{style_key}.ttf"
                return self._extract_from_zip(response.content, output_file, font_info["name"])
        except:
            pass
        
        return False
    
    def download_all_fonts(self, callback=None):
        """
        Download all fonts
        
        Args:
            callback: Optional callback function(style_key, success, message)
        
        Returns:
            Dict of {style_key: success}
        """
        results = {}
        
        for style_key in GOOGLE_FONTS:
            font_file = self.fonts_dir / f"{style_key}.ttf"
            
            if font_file.exists():
                results[style_key] = True
                if callback:
                    callback(style_key, True, f"{GOOGLE_FONTS[style_key]['name']} already exists")
            else:
                success = self.download_font(style_key)
                results[style_key] = success
                if callback:
                    status = "downloaded" if success else "failed"
                    callback(style_key, success, f"{GOOGLE_FONTS[style_key]['name']} {status}")
        
        return results
    
    def get_available_fonts(self):
        """
        Get list of available fonts (downloaded)
        
        Returns:
            List of (style_key, font_name, font_path)
        """
        available = []
        
        for style_key, font_info in GOOGLE_FONTS.items():
            font_file = self.fonts_dir / f"{style_key}.ttf"
            if font_file.exists():
                available.append((style_key, font_info["name"], str(font_file)))
        
        return available
    
    def get_missing_fonts(self):
        """
        Get list of fonts that need to be downloaded
        
        Returns:
            List of (style_key, font_name)
        """
        missing = []
        
        for style_key, font_info in GOOGLE_FONTS.items():
            font_file = self.fonts_dir / f"{style_key}.ttf"
            if not font_file.exists():
                missing.append((style_key, font_info["name"]))
        
        return missing
    
    def get_font_info(self, style_key):
        """Get info about a font"""
        return GOOGLE_FONTS.get(style_key, {})


def ensure_fonts_available(fonts_dir):
    """
    Ensure fonts are available, download if necessary
    
    Args:
        fonts_dir: Path to fonts directory
    
    Returns:
        FontManager instance
    """
    manager = FontManager(fonts_dir)
    missing = manager.get_missing_fonts()
    
    if missing:
        print(f"Missing {len(missing)} fonts. Downloading...")
        manager.download_all_fonts()
    
    return manager
