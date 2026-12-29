import sys
from PySide6.QtWidgets import QApplication, QWidget 


class OscilloscopeGUI(QWidget):

    def __init__(self):
        super().__init__()

        # Configure window properties
        self.setWindowTitle("Oscilloscope")
        self.resize(1000, 600)


if __name__ == "__main__":
    # Create the GUI application
    app = QApplication(sys.argv)

    # Create an instance of the oscilloscope GUI
    window = OscilloscopeGUI()

    # Display the window
    window.show()

    # Start the event loop and exit with the returned status code
    sys.exit(app.exec())
