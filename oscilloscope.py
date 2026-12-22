import numpy as np
import matplotlib.pyplot as plt

def oscilloscope(signal, fs):


    # Time vector
    N = len(signal)
    t = np.arange(N) / fs

    # Plot the signal
    plt.plot(t, signal)
    plt.xlabel('Time [s]')
    plt.ylabel('Amplitude')
    plt.title('Oscilloscope View')
    plt.xlim(0, 0.01)
    plt.grid()
    plt.show()

# Test oscilloscope
if __name__ == "__main__":

    from signal_generator import sine_wave

    # Signal parameters
    fs = 48000 # Sampling frequency [Hz]
    duration = 2 # Duration [s]
    f = 440 # Frequency [Hz]
    A = 0.1 # Amplitude
    phi = 0 # Phase [radians]

    # Time vector
    t = np.arange(0, duration, 1/fs)

    # Generate signal
    x = sine_wave(t, f, A, phi)

    # Send signal to oscilloscope
    oscilloscope(x, fs)