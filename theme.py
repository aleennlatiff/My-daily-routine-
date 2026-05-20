# CSS Styles for the Cute Planner

WINDOW_BG = "background-color: #ffe6ea;"

TITLE_STYLE = "color: #d10056; font-size: 18px; font-weight: bold; margin: 10px;"

GROUP_BOX_STYLE = """
    QGroupBox {
        color: #d10056; 
        font-weight: bold; 
        border: 2px solid #ffb3c6; 
        border-radius: 10px; 
        margin-top: 10px;
        padding-top: 15px;
    }
"""

CHECKBOX_STYLE = "color: #ff4d88; font-size: 13px;"

BUTTON_STYLE = """
    QPushButton {
        background-color: #ffb3c6; 
        color: #d10056; 
        font-weight: bold; 
        border-radius: 15px; 
        padding: 12px;
        font-size: 14px;
    }
    QPushButton:hover {
        background-color: #ff99b3;
    }
"""

QUOTE_STYLE = "color: #d10056; font-size: 14px; font-weight: bold; margin-top: 10px;"

# Progress Bar Style
PROGRESS_BAR_STYLE = """
    QProgressBar {
        border: 2px solid #ffb3c6;
        border-radius: 10px;
        text-align: center;
        color: #d10056;
        font-weight: bold;
        background-color: #ffffff;
    }
    QProgressBar::chunk {
        background-color: #ff99b3;
        border-radius: 8px;
    }
"""