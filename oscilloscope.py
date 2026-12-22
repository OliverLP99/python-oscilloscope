import numpy as np
import matplotlib.pyplot as plt

def oscilloscope(signal, fs):

    # Window parameters
    N = len(signal) 

    # Horizontal settings
    time_per_div = 0.001 # Time per division [s/div]
    horizontal_divs = 10 # Number of horizontal divisions

    # Vertical settings
    amplitude_per_div = 0.05 # Amplitude per division
    vertical_divs = 8 # Number of vertical divisions

    amplitude_limit = amplitude_per_div * vertical_divs / 2 # Amplitude limit
    window_duration = time_per_div * horizontal_divs # Window duration [s]
    window_size = int(fs * window_duration) # Window size [samples]
    num_windows = N // window_size

    # Time vector
    t = np.arange(window_size) / fs

    # Initialize plot
    fig, ax = plt.subplots()
    fig.patch.set_facecolor('#101010') # Dark background
    ax.set_facecolor('#0A0A0A') # Dark background
    line, = ax.plot(t, signal[:window_size],
                    color='#00FF66', linewidth=1.5) # Bright green line

    # Plot settings
    ax.set_xlabel('Time [s]', color='white') # White label
    ax.set_ylabel('Amplitude', color='white') # White label
    ax.set_title('Oscilloscope', color='white') # White title
    ax.tick_params(colors='white') # White ticks

    # Axis limits
    ax.set_xlim(0, window_duration)
    ax.set_ylim(-amplitude_limit, amplitude_limit)

    # Grid divisions
    ax.set_xticks(np.linspace(0, window_duration, horizontal_divs + 1))
    ax.set_yticks(np.linspace(-amplitude_limit, amplitude_limit, vertical_divs + 1))

    # Grid styling
    ax.grid(True, color='#404040', linewidth=0.6) # Dark gray grid lines

    # Border styling
    for spine in ax.spines.values():
        spine.set_color('#808080') # Gray border

    # Center reference lines
    ax.axhline(0, color='#707070', linewidth=1)
    ax.axvline(window_duration / 2, color='#707070', linewidth=1)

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