import numpy as np
import matplotlib.pyplot as plt
import time
import sounddevice as sd

def oscilloscope(signal, fs, signal2=None, mode='time', play_audio=False):

    # Validate input
    if mode == 'xy' and signal2 is None:
        raise ValueError("XY mode requires two signals.")
    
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
    trigger_channel = 1 # 1 or 2
    trigger_mode = 'auto' # 'auto' or 'normal'
    trigger_timeout = 0.05 # Timeout  [s]

    # Find trigger points
    if mode == 'time':

        # Select trigger channel
        if trigger_channel == 1:
            trigger_signal = signal

        elif trigger_channel == 2 and signal2 is not None:
            trigger_signal = signal2

        else:
            raise ValueError("Invalid trigger channel.")

        # Validate trigger mode
        if trigger_mode not in ('auto', 'normal'):
            raise ValueError("Invalid trigger mode.")

        # Detect trigger points
        trigger_points = []

        for i in range(N-1):

            if trigger_edge == 'rising':
                if trigger_signal[i] < trigger_level and trigger_signal[i + 1] >= trigger_level:
                    trigger_points.append(i + 1)

            elif trigger_edge == 'falling':
                if trigger_signal[i] > trigger_level and trigger_signal[i + 1] <= trigger_level:
                    trigger_points.append(i + 1)

        trigger_points = np.array(trigger_points, dtype=int)

        
    amplitude_limit = amplitude_per_div * vertical_divs / 2 # Amplitude limit
    window_duration = time_per_div * horizontal_divs # Window duration [s]
    window_size = int(fs * window_duration) # Window size [samples]

    # Time vector
    t = np.arange(window_size) / fs

    # Initialize plot
    fig, ax = plt.subplots()
    fig.patch.set_facecolor('#101010') # Dark background
    ax.set_facecolor('#0A0A0A') # Dark background

    # Initialize channels
    if mode == 'time':

        # Channel 1
        line1, = ax.plot(t, signal[:window_size],
                        color='#00FF66', linewidth=1.5,
                        label='CH1')

        # Channel 2
        if signal2 is not None:
            line2, = ax.plot(t, signal2[:window_size],
                            color='#FFDD00', linewidth=1.5,
                            label='CH2')
    elif mode =='xy':

        # XY plot
        line_xy, = ax.plot(signal[:window_size],
                           signal2[:window_size],
                           color='#00FF66', linewidth=1.5,)
    
    # Plot settings
    ax.tick_params(colors='white')

    if mode == 'time':
        ax.set_title('Oscilloscope', color='white')
        ax.set_xlabel('Time [s]', color='white')
        ax.set_ylabel('Amplitude', color='white')

        ax.legend(loc='upper right',
                  facecolor='#101010',
                  edgecolor='#808080',
                  labelcolor='white')

        # Axis limits
        ax.set_xlim(0, window_duration)
        ax.set_ylim(-amplitude_limit, amplitude_limit)

        # Grid divisions
        ax.set_xticks(np.linspace(0, window_duration, horizontal_divs + 1))
        ax.set_yticks(np.linspace(-amplitude_limit, amplitude_limit, vertical_divs + 1))

    elif mode == 'xy':
        ax.set_title('Oscilloscope - XY Mode', color='white')
        ax.set_xlabel('CH1 - X', color='white')
        ax.set_ylabel('CH2 - Y', color='white')

        # Axis limits
        ax.set_xlim(-amplitude_limit, amplitude_limit)
        ax.set_ylim(-amplitude_limit, amplitude_limit)
        ax.set_aspect('equal')

        # Grid divisions
        ax.set_xticks(np.linspace(-amplitude_limit, amplitude_limit, vertical_divs + 1))
        ax.set_yticks(np.linspace(-amplitude_limit, amplitude_limit, vertical_divs + 1))

    # Grid styling
    ax.grid(True, color='#404040', linewidth=0.6) # Dark gray grid lines

    # Border styling
    for spine in ax.spines.values():
        spine.set_color('#808080') # Gray border

    # Center reference lines
    ax.axhline(0, color='#707070', linewidth=1) # Horizontal center line
    
    if mode == 'time':
        ax.axvline(window_duration / 2, color='#707070', linewidth=1) # Vertical center line

    elif mode == 'xy':
        ax.axvline(0, color='#707070', linewidth=1) # Vertical center line

    # Prepare audio signal
    if play_audio:
        if signal2 is not None:
            audio = np.column_stack((signal, signal2))
        else:
            audio = signal

    # Start audio playback
    if play_audio:
        sd.play(audio, fs)

    # Real-Time visualization
    start_time = time.perf_counter()

    while True:
        elapsed_time  = time.perf_counter() - start_time
        current_sample = int(elapsed_time * fs)

        # Stop when signal ends or windows closes
        if current_sample >= N or not plt.fignum_exists(fig.number):
            break

        # Time mode
        if mode == 'time':

            # Wait for a complete window
            if current_sample < window_size:
                plt.pause(0.001)
                continue

            # Find latest trigger with a complete window
            idx = np.searchsorted(trigger_points,
                                  current_sample - window_size,
                                  side='right') -1

            # Latest possible window start
            latest_start = current_sample - window_size

            # Normal trigger mode
            if trigger_mode == "normal":

                if idx < 0:
                    plt.pause(0.001)
                    continue

                start = trigger_points[idx]

            # Auto trigger mode
            elif trigger_mode == 'auto':

                if idx >= 0 and latest_start - trigger_points[idx] <= trigger_timeout * fs:
                    start = trigger_points[idx]

                else:
                    start = latest_start

            stop = start + window_size

            # Update channel 1
            window1 = signal[start:stop]
            line1.set_ydata(window1)

            # Update channel 2
            if signal2 is not None:
                window2 = signal2[start:stop]
                line2.set_ydata(window2)

        # XY mode
        elif mode == 'xy':

            stop = current_sample
            start = max(0, stop - window_size)

            window1 = signal[start:stop]
            window2 = signal2[start:stop]

            line_xy.set_data(window1, window2)

        plt.pause(0.001)

    # Wait for audio playback to finish
    if play_audio:
        sd.wait()
    #plt.show()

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
    f2 = 441 # Frequency [Hz]
    A2 = 0.1 # Amplitude
    phi2 = 0 # Phase [radians]

    # Time vector
    t = np.arange(0, duration, 1/fs)

    # Generate signal
    x = sine_wave(t, f1, A1, phi1)
    y = sine_wave(t, f2, A2, phi2)

    # Send signal to oscilloscope
    oscilloscope(x, fs, y, mode='xy', play_audio=True)