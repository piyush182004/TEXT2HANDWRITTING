"""
UI Components for Handwriting Generator
Handles sidebar settings and UI elements
"""
import streamlit as st
from datetime import datetime
import config
from src.font_manager import GOOGLE_FONTS


def render_header():
    """Render main header"""
    st.markdown('<div class="main-header">✍️ Handwriting Generator</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">Transform your text into realistic handwritten assignments</div>',
        unsafe_allow_html=True
    )


def render_footer():
    """Render footer"""
    st.divider()
    st.markdown("""
    <div class="footer">
        <p>Made with ❤️ using Streamlit</p>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar_settings(font_manager):
    """
    Render sidebar with all settings
    
    Returns:
        dict: All settings from sidebar
    """
    with st.sidebar:
        st.header("⚙️ Handwriting Style")
        
        # Style selection
        style_names = list(config.HANDWRITING_STYLES.keys())
        selected_style = st.selectbox(
            "Select Handwriting Style",
            style_names,
            format_func=lambda x: f"{x}",
            help="Choose a handwriting style with unique characteristics"
        )
        
        st.divider()
        
        # Page type
        st.subheader("📄 Page Type")
        page_type = st.radio(
            "Select page type:",
            ["ruled", "blank", "college", "wide", "dotted", "graph"],
            help="Choose the type of paper background",
            format_func=lambda x: {
                "ruled": "📏 Ruled (Standard)",
                "blank": "⬜ Blank",
                "college": "📐 College Ruled",
                "wide": "📋 Wide Ruled",
                "dotted": "•• Dotted",
                "graph": "📊 Graph"
            }[x]
        )
        
        st.divider()
        
        # Font settings
        st.subheader("🔤 Font Settings")
        font_size = st.slider("Font Size:", 30, 80, 48, 5, help="Adjust the size of handwriting")
        line_spacing = st.slider("Line Spacing:", 60, 150, 95, 5, help="Space between lines (higher = more natural)")
        
        st.divider()
        
        # Ink color
        st.subheader("🎨 Ink Color")
        ink_preset = st.selectbox("Select ink color:", ["Blue", "Black", "Dark Blue", "Deep Blue (Realistic)", "Dark Green"])
        ink_colors = {
            "Blue": (0, 0, 255),
            "Black": (0, 0, 0),
            "Dark Blue": (0, 0, 139),
            "Deep Blue (Realistic)": (0, 51, 153),  # Real pen ink - prints well
            "Dark Green": (0, 100, 0)
        }
        ink_color = ink_colors[ink_preset]
        
        st.divider()
        
        # Advanced options
        with st.expander("🔧 Advanced Options"):
            add_variation = st.checkbox("Natural handwriting variation", value=True, 
                                       help="Add slight variations to make handwriting more natural")
            margin_left = st.number_input("Left Margin (px)", value=220, step=10, 
                                         help="Optimized for maximum text fit")
            margin_right = st.number_input("Right Margin (px)", value=220, step=10,
                                          help="Optimized for maximum text fit")
            margin_top = st.number_input("Top Margin (px)", value=280, step=10,
                                        help="Optimized for maximum text fit")
        
    
    return {
        "selected_style": selected_style,
        "page_type": page_type,
        "font_size": font_size,
        "line_spacing": line_spacing,
        "ink_color": ink_color,
        "add_variation": add_variation,
        "margin_left": int(margin_left),
        "margin_right": int(margin_right),
        "margin_top": int(margin_top)
    }


def render_text_input():
    """
    Render text input section
    
    Returns:
        tuple: (input_text, student_name, assignment_date, subject, generate_button)
    """
    st.header("📝 Input Text")
    
    # Header information
    with st.expander("➕ Add Assignment Header (Optional)"):
        student_name = st.text_input("Name:", placeholder="John Doe")
        assignment_date = st.date_input("Date:", datetime.now())
        subject = st.text_input("Subject:", placeholder="Mathematics")
    
    # Text input
    input_text = st.text_area(
        "Enter your text here:",
        height=400,
        placeholder="Type or paste your assignment text here...\n\n"
                   "You can write multiple paragraphs.\n"
                   "Press Enter twice for line breaks (useful for Q&A format).\n\n"
                   "Example:\n"
                   "Q1. What is photosynthesis?\n\n"
                   "Answer: Photosynthesis is the process...\n\n"
                   "Q2. Define gravity.\n\n"
                   "Answer: Gravity is a force...",
        help="Enter text - use blank lines to create spacing between paragraphs/questions"
    )
    
    st.divider()
    generate_button = st.button("🚀 Generate Handwriting", type="primary")
    
    return input_text, student_name, assignment_date, subject, generate_button
