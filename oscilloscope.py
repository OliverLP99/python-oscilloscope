import numpy as np
import matplotlib.pyplot as plt

def oscilloscope(signal, fs, signal2=None):

    # Window parameters
    N = len(signal) 

    # Horizontal settings
    time_per_div = 0.001 # Time per division [s/div]
    horizontal_divs = 10 # Number of horizontal divisions

    # Vertical settings
    amplitude_per_div = 0.05 # Amplitude per division
    vertical_divs = 8 # Number of vertical divisions

    # Trigger settings
    trigger_level = 0
    trigger_edge = 'rising' # 'rising' or 'falling'

    # Find trigger points
    trigger_points = []

    for i in range(N-1):

        if trigger_edge == 'rising':
            if signal[i] < trigger_level and signal[i + 1] >= trigger_level:
                trigger_points.append(i + 1)

        elif trigger_edge == 'falling':
            if signal[i] > trigger_level and signal[i + 1] <= trigger_level:
                trigger_points.append(i + 1)

        
    amplitude_limit = amplitude_per_div * vertical_divs / 2 # Amplitude limit
    window_duration = time_per_div * horizontal_divs # Window duration [s]
    window_size = int(fs * window_duration) # Window size [samples]

    # Time vector
    t = np.arange(window_size) / fs

    # Initialize plot
    fig, ax = plt.subplots()
    fig.patch.set_facecolor('#101010') # Dark background
    ax.set_facecolor('#0A0A0A') # Dark background

    # Channel 1
    line1, = ax.plot(t, signal[:window_size],
                     color='#00FF66', linewidth=1.5,
                     label='CH1')

    # Channel 2
    if signal2 is not None:
        line2, = ax.plot(t, signal2[:window_size],
                         color='#FFDD00', linewidth=1.5,
                         label='CH2')

    # Plot settings
    ax.set_xlabel('Time [s]', color='white') # White label
    ax.set_ylabel('Amplitude', color='white') # White label
    ax.set_title('Oscilloscope', color='white') # White title
    ax.legend(loc='upper right',
              facecolor='#101010',
              edgecolor='#808080',
              labelcolor='white')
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
    next_start = 0

    for trigger in trigger_points:

        # Skip overlapping windows
        if trigger < next_start:
            continue

        start = trigger
        stop = start + window_size

        # Stop if insufficient samples remain
        if stop > N:
            break

        # Update channel 1
        window1 = signal[start:stop]
        line1.set_ydata(window1)

        # Update channel 2
        if signal2 is not None:
            window2 = signal2[start:stop]
            line2.set_ydata(window2)

        plt.pause(window_duration) # Pause for window duration

        next_start = stop

    plt.show()

# Test oscilloscope
if __name__ == "__main__":

    from signal_generator import sine_wave

    # Signal parameters
    fs = 48000 # Sampling frequency [Hz]
    duration = 2 # Duration [s]
    
    # Channel 1 (X)
    f1 = 440 # Frequency [Hz]
    A1 = 0.1 # Amplitude
    phi1 = 0 # Phase [radians]

    # Channel 2 (Y)
    f2 = 440 # Frequency [Hz]
    A2 = 0.1 # Amplitude
    phi2 = np.pi / 2 # Phase [radians]

    # Time vector
    t = np.arange(0, duration, 1/fs)

    # Generate signal
    x = sine_wave(t, f1, A1, phi1)
    y = sine_wave(t, f2, A2, phi2)

    # Send signal to oscilloscope
    oscilloscope(x, fs, y)