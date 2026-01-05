"""
Page template generator for different page types
"""
from PIL import Image, ImageDraw
import config


class PageTemplate:
    """Generate different types of page backgrounds"""
    
    def __init__(self, width=config.PAGE_WIDTH, height=config.PAGE_HEIGHT):
        self.width = width
        self.height = height
    
    def create_blank_page(self, background_color=(255, 255, 255)):
        """
        Create a blank white page
        
        Args:
            background_color: RGB tuple for background
        
        Returns:
            PIL Image
        """
        return Image.new('RGB', (self.width, self.height), background_color)
    
    def create_ruled_page(self, 
                         line_spacing=config.DEFAULT_LINE_SPACING,
                         line_color=config.RULED_LINE_COLOR,
                         line_width=config.RULED_LINE_WIDTH,
                         margin_left=config.DEFAULT_MARGIN_LEFT,
                         margin_top=config.DEFAULT_MARGIN_TOP,
                         background_color=(255, 255, 255)):
        """
        Create a ruled page with horizontal lines
        
        Args:
            line_spacing: Space between lines in pixels
            line_color: RGB tuple for line color
            line_width: Width of the ruled lines
            margin_left: Left margin for vertical line
            margin_top: Top margin before first line
            background_color: RGB tuple for background
        
        Returns:
            PIL Image
        """
        # Create blank page
        img = Image.new('RGB', (self.width, self.height), background_color)
        draw = ImageDraw.Draw(img)
        
        # Draw left margin line (red vertical line)
        margin_line_x = margin_left - 50
        draw.line(
            [(margin_line_x, 0), (margin_line_x, self.height)],
            fill=(255, 200, 200),
            width=3
        )
        
        # Draw horizontal ruled lines
        y = margin_top
        while y < self.height - config.DEFAULT_MARGIN_BOTTOM:
            draw.line(
                [(margin_left, y), (self.width - config.DEFAULT_MARGIN_RIGHT, y)],
                fill=line_color,
                width=line_width
            )
            y += line_spacing
        
        return img
    
    def create_college_ruled_page(self):
        """
        Create a college-ruled page (narrower spacing)
        
        Returns:
            PIL Image
        """
        return self.create_ruled_page(line_spacing=60)
    
    def create_wide_ruled_page(self):
        """
        Create a wide-ruled page (wider spacing)
        
        Returns:
            PIL Image
        """
        return self.create_ruled_page(line_spacing=100)
    
    def create_graph_page(self, grid_size=50):
        """
        Create a graph/grid page
        
        Args:
            grid_size: Size of each grid square in pixels
        
        Returns:
            PIL Image
        """
        img = Image.new('RGB', (self.width, self.height), (255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        # Draw vertical lines
        x = 0
        while x < self.width:
            color = (220, 220, 220) if x % (grid_size * 5) != 0 else (180, 180, 180)
            draw.line([(x, 0), (x, self.height)], fill=color, width=1)
            x += grid_size
        
        # Draw horizontal lines
        y = 0
        while y < self.height:
            color = (220, 220, 220) if y % (grid_size * 5) != 0 else (180, 180, 180)
            draw.line([(0, y), (self.width, y)], fill=color, width=1)
            y += grid_size
        
        return img
    
    def create_dotted_page(self, dot_spacing=80):
        """
        Create a page with dotted guidelines
        
        Args:
            dot_spacing: Space between dots in pixels
        
        Returns:
            PIL Image
        """
        img = Image.new('RGB', (self.width, self.height), (255, 255, 255))
        draw = ImageDraw.Draw(img)
        
        # Draw dots
        y = config.DEFAULT_MARGIN_TOP
        while y < self.height - config.DEFAULT_MARGIN_BOTTOM:
            x = config.DEFAULT_MARGIN_LEFT
            while x < self.width - config.DEFAULT_MARGIN_RIGHT:
                draw.ellipse(
                    [(x-2, y-2), (x+2, y+2)],
                    fill=(200, 200, 200)
                )
                x += dot_spacing
            y += dot_spacing
        
        return img
    
    def add_header(self, img, name="", date="", subject=""):
        """
        Add header information to the page
        
        Args:
            img: PIL Image
            name: Student name
            date: Date
            subject: Subject
        
        Returns:
            Modified PIL Image
        """
        draw = ImageDraw.Draw(img)
        
        # Try to use a simple font for header
        try:
            from PIL import ImageFont
            font = ImageFont.load_default()
        except:
            font = None
        
        header_y = 100
        line_height = 40
        
        if name:
            draw.text((config.DEFAULT_MARGIN_LEFT, header_y), 
                     f"Name: {name}", fill=(0, 0, 0), font=font)
            header_y += line_height
        
        if date:
            draw.text((config.DEFAULT_MARGIN_LEFT, header_y), 
                     f"Date: {date}", fill=(0, 0, 0), font=font)
            header_y += line_height
        
        if subject:
            draw.text((config.DEFAULT_MARGIN_LEFT, header_y), 
                     f"Subject: {subject}", fill=(0, 0, 0), font=font)
        
        return img
