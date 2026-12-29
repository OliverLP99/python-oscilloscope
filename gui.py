import sys
import pyqtgraph as pg
import numpy as np
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout 
from signal_generator import sine_wave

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

        # Create an ampty signal curve
        self.curve = self.display.plot(pen="g")

    def start_oscilloscope(self):
        # Start the oscilloscope
        print("Oscilloscope started")

        # Update control button states
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)

        # Signal parameters
        fs = 48000          # Sampling freq. [Hz]
        duration = 0.01     # Signal duration [s]
        f = 440             # Signal freq. [Hz]
        A = 0.1             # Amplitude
        phi = 0             # Phase [rad]

        # Create time vector
        t = np.arange(0, duration, 1/fs)

        # Generate sinusoidal signal
        x = sine_wave(t, f, A, phi)

        # Update the displayed signal
        self.curve.setData(t, x)

        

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
