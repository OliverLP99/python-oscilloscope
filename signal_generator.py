import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# x(t) = A * sin(2 * pi * f * t + phi)

# Functions
def sine_wave(t, f, A, phi):
    return A * np.sin(2 * np.pi * f * t + phi)


# Test signal generator
if __name__ == "__main__":

    # Signal parameters
    fs = 48000 # Sampling frequency [Hz]
    duration = 2 # Duration [s]

    # Channel 1(X)
    f1 = 440 # Frequency [Hz]
    A1 = 0.1 # Amplitude
    phi1 = 0 # Phase [radians]

    # Channel 2(Y)
    f2 = 440 # Frequency [Hz]
    A2 = 0.1 # Amplitude
    phi2 = np.pi/2 # Phase [radians]

    # Time vector
    t = np.arange(0, duration, 1/fs)

    # Generate the signal
    x = sine_wave(t, f1, A1, phi1)
    y = sine_wave(t, f2, A2, phi2)

    # Combine the signals into a stereo signal
    stereo = np.column_stack((x, y))

    # Plot the signal
    plt.plot(t, x, label='Channel 1 (X)')
    plt.plot(t, y, label='Channel 2 (Y)')
    plt.xlabel('Time [s]')
    plt.ylabel('Amplitude')
    plt.title('Sine Wave Signal')
    plt.xlim(0, 0.01)
    plt.grid()
    plt.legend()

    # Play signal
    sd.play(stereo, fs)
    sd.wait()

    # Show the plot
    plt.show()
