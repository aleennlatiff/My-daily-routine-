import sys
from PySide6.QtWidgets import QApplication

# Import the main view
from views import CuteApp

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CuteApp()
    window.show()
    sys.exit(app.exec())