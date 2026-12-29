import sys
import pyqtgraph as pg
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout 


class OscilloscopeGUI(QWidget):

    def __init__(self):
        super().__init__()

        # Configure window properties
        self.setWindowTitle("Oscilloscope")
        self.resize(1000, 600)

        # Create oscilloscope display
        self.display = pg.PlotWidget()

        # Configure oscilloscope display
        self.display.setBackground("black")
        self.display.showGrid(x=True, y=True)
        self.display.setLabel("bottom", "Time", units="s")
        self.display.setLabel("left", "Amplitude")

        # Create control buttons
        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")

        # Set initial button states
        self.stop_button.setEnabled(False)

        # Create a vertical and horizontal layout
        layout_vertical = QVBoxLayout()
        layout_horizontal = QHBoxLayout()

        # Add buttons to the layout
        layout_horizontal.addWidget(self.start_button)
        layout_horizontal.addWidget(self.stop_button)

        # Add oscilloscope display and control buttons to the vertical layout
        layout_vertical.addWidget(self.display)
        layout_vertical.addLayout(layout_horizontal)

        # Apply the layout to the window
        self.setLayout(layout_vertical)

        # Connect the control buttons to their corresponding method
        self.start_button.clicked.connect(self.start_oscilloscope)
        self.stop_button.clicked.connect(self.stop_oscilloscope)

    def start_oscilloscope(self):
        # Start the oscilloscope
        print("Oscilloscope started")

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)

    def stop_oscilloscope(self):
        # Stop the oscilloscope
        print("Oscilloscope stopped")

        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)

        


if __name__ == "__main__":
    # Create the GUI application
    app = QApplication(sys.argv)

    # Create an instance of the oscilloscope GUI
    window = OscilloscopeGUI()

    # Display the window
    window.show()

    # Start the event loop and exit with the returned status code
    sys.exit(app.exec())
