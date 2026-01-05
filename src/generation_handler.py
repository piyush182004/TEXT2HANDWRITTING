"""
Generation and Preview Handler
Handles handwriting generation and display logic
"""
import streamlit as st
from PIL import Image
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader

from src.generators import FontBasedGenerator
from src.page_templates import PageTemplate


def generate_handwriting(input_text, settings, header_info):
    """
    Generate handwriting pages
    
    Args:
        input_text: Text to convert
        settings: Settings dict from sidebar
        header_info: Tuple of (name, date, subject)
    
    Returns:
        List of PIL Images or None
    """
    try:
        generator = FontBasedGenerator(style_name=settings["selected_style"])
        
        name_str, assignment_date, subject_str = header_info
        date_str = assignment_date.strftime("%B %d, %Y") if name_str or subject_str else ""
        
        pages = generator.generate(
            text=input_text,
            page_type=settings["page_type"],
            font_size=settings["font_size"],
            line_spacing=settings["line_spacing"],
            margin_left=settings["margin_left"],
            margin_right=settings["margin_right"],
            margin_top=settings["margin_top"],
            ink_color=settings["ink_color"],
            add_variation=settings["add_variation"],
            name=name_str,
            date=date_str,
            subject=subject_str
        )
        
        return pages
    except Exception as e:
        st.error(f"❌ Error generating handwriting: {str(e)}")
        st.info("💡 Tip: Make sure fonts are properly set up.")
        return None


def render_preview_and_download():
    """Render preview and download section"""
    st.header("👁️ Preview")
    
    if 'generated_pages' in st.session_state:
        pages = st.session_state['generated_pages']
        
        # Page selector
        if len(pages) > 1:
            page_num = st.select_slider(
                "Select page:",
                options=list(range(1, len(pages) + 1)),
                format_func=lambda x: f"Page {x} of {len(pages)}"
            )
        else:
            page_num = 1
        
        # Display current page
        current_page = pages[page_num - 1]
        preview = current_page.copy()
        preview.thumbnail((800, 1130), Image.Resampling.LANCZOS)
        st.image(preview, caption=f"Page {page_num}", use_container_width=True)
        
        # Download section
        st.divider()
        st.subheader("💾 Download")
        
        # Create PDF with all pages
        pdf_buf = io.BytesIO()
        pdf = canvas.Canvas(pdf_buf, pagesize=A4)
        
        for page in pages:
            # Convert PIL Image to reportlab ImageReader
            img_buf = io.BytesIO()
            page.save(img_buf, format='PNG', quality=95, dpi=(300, 300))
            img_buf.seek(0)
            img_reader = ImageReader(img_buf)
            
            # Get A4 dimensions in points (595.27 x 841.89)
            width, height = A4
            
            # Draw image to exactly fit A4 page (our images are already A4 at 300 DPI)
            # No scaling or aspect ratio preservation - exact 1:1 mapping
            pdf.drawImage(img_reader, 0, 0, width=width, height=height, 
                         preserveAspectRatio=False, anchor='sw')
            pdf.showPage()
        
        pdf.save()
        pdf_buf.seek(0)
        
        # Single download button for PDF
        st.download_button(
            label="📄 Download PDF" if len(pages) > 1 else "📄 Download Page as PDF",
            data=pdf_buf,
            file_name="handwriting.pdf",
            mime="application/pdf",
            use_container_width=True
        )
    else:
        # Show placeholder
        render_placeholder()


def render_placeholder():
    """Render placeholder when no pages generated"""
    st.info("👈 Enter text and click 'Generate Handwriting' to see preview")
    st.markdown("### Sample Preview")
    template = PageTemplate()
    sample_page = template.create_ruled_page()
    sample_preview = sample_page.copy()
    sample_preview.thumbnail((600, 850), Image.Resampling.LANCZOS)
    st.image(sample_preview, caption="Sample ruled page", use_container_width=True)
