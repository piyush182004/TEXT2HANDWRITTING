"""
Custom CSS styles for the Handwriting Generator application
"""

def get_custom_css():
    """
    Returns custom CSS for the Streamlit app
    
    Returns:
        str: CSS styles as a string
    """
    return """
    <style>
        /* Mobile responsive adjustments */
        @media (max-width: 768px) {
            .main-header {
                font-size: 1.8rem !important;
            }
            .sub-header {
                font-size: 0.9rem !important;
            }
            [data-testid="stSidebar"] {
                width: 100% !important;
            }
        }
        
        /* Main header styling */
        .main-header {
            font-size: 3rem;
            font-weight: bold;
            text-align: center;
            color: #1f77b4;
            margin-bottom: 1rem;
        }
        
        /* Subtitle styling */
        .sub-header {
            font-size: 1.2rem;
            text-align: center;
            color: #666;
            margin-bottom: 2rem;
        }
        
        /* Info boxes */
        .info-box {
            background-color: #f0f8ff;
            padding: 1rem;
            border-radius: 0.5rem;
            border-left: 4px solid #1f77b4;
            margin: 1rem 0;
        }
        
        /* Success boxes */
        .success-box {
            background-color: #d4edda;
            padding: 1rem;
            border-radius: 0.5rem;
            border-left: 4px solid #28a745;
            margin: 1rem 0;
        }
        
        /* Button styling */
        .stButton>button {
            width: 100%;
            background-color: #1f77b4;
            color: white;
            font-size: 1.1rem;
            padding: 0.75rem;
            border-radius: 0.5rem;
            border: none;
            font-weight: bold;
        }
        
        .stButton>button:hover {
            background-color: #155a8a;
        }
        
        /* Footer styling */
        .footer {
            text-align: center;
            color: #666;
            margin-top: 2rem;
        }
    </style>
    """
