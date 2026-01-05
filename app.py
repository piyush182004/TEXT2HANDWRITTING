"""
Handwriting Generator - Main Application
Clean, modular entry point
"""
import streamlit as st

from src.font_manager import FontManager, GOOGLE_FONTS
from src.styles import get_custom_css
from src.ui_components import (
    render_header,
    render_footer,
    render_sidebar_settings,
    render_text_input
)
from src.generation_handler import (
    generate_handwriting,
    render_preview_and_download
)
import config


# Page configuration
st.set_page_config(
    page_title="Handwriting Generator",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)


@st.cache_resource
def initialize_fonts():
    """Initialize and download fonts on first run"""
    font_manager = FontManager(config.FONTS_DIR)
    missing = font_manager.get_missing_fonts()
    
    if missing:
        print(f"Downloading {len(missing)} handwriting fonts...")
        results = font_manager.download_all_fonts()
        downloaded = sum(1 for v in results.values() if v)
        print(f"Downloaded {downloaded}/{len(GOOGLE_FONTS)} fonts")
    
    return font_manager


def main():
    """Main application logic"""
    # Initialize fonts
    font_manager = initialize_fonts()
    
    # Render header
    render_header()
    
    # Get settings from sidebar
    settings = render_sidebar_settings(font_manager)
    
    # Main content columns
    col1, col2 = st.columns([1, 1])
    
    # Left column: Input
    with col1:
        input_text, student_name, assignment_date, subject, generate_button = render_text_input()
    
    # Right column: Preview and download
    with col2:
        if generate_button and input_text:
            with st.spinner("✨ Generating your handwriting..."):
                header_info = (student_name if student_name else "",
                              assignment_date,
                              subject if subject else "")
                
                pages = generate_handwriting(input_text, settings, header_info)
                
                if pages:
                    st.session_state['generated_pages'] = pages
                    st.session_state['page_count'] = len(pages)
                    st.success(f"✅ Successfully generated {len(pages)} page(s)!")
        
        render_preview_and_download()
    
    # Footer
    render_footer()


if __name__ == "__main__":
    main()
