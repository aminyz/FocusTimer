import sys
from PySide6.QtWidgets import QApplication
from core.database import Database
from ui.main_window import MainWindow


def load_stylesheet(app):
    """
    Load the dark theme QSS stylesheet
    """
    with open("themes/dark.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())


def main():
    """
    Entry point of the application
    """
    # Create Qt application
    app = QApplication(sys.argv)

    # Load dark theme
    load_stylesheet(app)

    # Initialize database
    db = Database()

    # Initialize and show main window
    window = MainWindow(db)
    window.show()

    # Run the Qt event loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
