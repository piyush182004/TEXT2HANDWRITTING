# Handwriting Generator

A professional Streamlit application that converts digital text into realistic handwritten output. Perfect for creating natural-looking handwritten documents.A mini project made for fun for faster assignment work .Use at your own risk.lol

## Features

- 🖊️ **9 Handwriting Styles** - From neat to messy
- 📄 **Multiple Page Types** - Ruled, blank, college, dotted, graph
- 🎨 **Customizable** - Font size, spacing, margins, colors
- 📝 **Paragraph Support** - Preserves line breaks for Q&A format
- 💾 **High Quality** - PNG export with natural appearance
- 🚀 **Easy to Use** - Simple web interface
- 📥 **Auto Download** - Fonts downloaded automatically

## Installation

**Prerequisites**: Python 3.8 or higher

1. **Clone the repository**:
```bash
git clone <repository-url>
cd handwriting-generator
```

2. **Create virtual environment**:
```bash
python -m venv venv
```

3. **Activate virtual environment**:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Quick Start

```bash
|-------|-------------|
| Style 1 - Casual Script | Casual, friendly handwriting |
| Style 2 - Neat Print | Clear, legible writing |
| Style 3 - Elegant Cursive | Flowing cursive style |
| Style 4 - Student Notes | Quick note-taking style |
| Style 5 - Professional | Clean, readable handwriting |
| Style 6 - Messy/Ugly | Irregular, chaotic style |
| Style 7 - Childlike | Innocent, uneven writing |
| Style 8 - Bold & Heavy | Thick, bold strokes |
| Style 9 - Shaky/Nervous | Trembling handal letters |
| Style 2 - Neat Print | Clear, legible | Professional work |
| Style 3 - Elegant Cursive | Flowing cursive | Formal writing |
| Style 4 - Student Notes | Quick, informal | Class notes |
| Style 5 - Professional | Clean, readable | Business docs |
| Style 6 - Messy/Ugly | Irregular, chaotic | Authentic messy look |
| Style 7 - Childlike | Innocent, uneven | Young student style |
| Style 8 - Bold & Heavy | Thick strokes | Emphasis |
| Style 9 - Shaky/Nervous | Trembling hand | Nervous writing |

## Project Structure

```
handwriting-generator/
├── app.py                     # Main application
├── config.py                  # Settings & styles
├── requirements.txt           # Dependencies
├── README.md                  # Documentation
├── LICENSE                    # MIT License
├── .gitignore                 # Git ignore rules
├── fonts/                     # Font files (auto-downloaded)
├── output/                    # Generated images
└── src/
    ├── font_manager.py        # Font downloading
    ├── page_templates.py      # Page backgrounds
    ├── utils.py               # Helper functions
    ├── styles.py              # UI styling
    └── generators/
        ├── __init__.py
        └── font_generator.py  # Core generator
```

## Usage

1. **Launch the application**:
   ```bash
   streamlit run app.py
   ```

2. **Select your preferences**:
   - Choose handwriting style from 9 unique options
   - Select page type (ruled, blank, college, dotted, graph, wide)
   - Adjust font size and line spacing
   - Pick ink color

3. **Enter your text**:
   - Type or paste your content
   - Optionally add assignment header (name, date, subject)

4. **Generate and download**:
   - Click "Generate Handwriting"
   - Preview the output
   - Download individual pages or all as ZIP

## Technologies

- **Streamlit** - Web interface
- **Pillow** - Image processing
- **Requests** - Font downloading
- **FontTools** - Font handling

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions, please open an issue on GitHub.
