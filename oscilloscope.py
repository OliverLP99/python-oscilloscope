import numpy as np
import matplotlib.pyplot as plt

def oscilloscope(signal, fs):

    # Window parameters
    N = len(signal) 
    window_duration = 0.01 # Window duration [s]
    window_size = int(fs * window_duration) # Window size [samples]
    num_windows = N // window_size

    # Time vector
    t = np.arange(window_size) / fs

    # Initialize plot
    fig, ax = plt.subplots()
    line, = ax.plot(t, signal[:window_size])

    ax.set_xlabel('Time [s]')
    ax.set_ylabel('Amplitude')
    ax.set_title('Oscilloscope')
    ax.set_xlim(0, window_duration)
    ax.grid()

    # Update plot
    for i in range(num_windows):
        start = i * window_size
        stop = (i + 1) * window_size
        window = signal[start:stop]

        line.set_ydata(window)
        plt.pause(window_duration)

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