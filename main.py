import numpy as np
from signal_generator import sine_wave
from oscilloscope import oscilloscope


def main():

    # General settings
    source = 'generator' # 'generator' or 'file'
    mode = 'xy'
    play_audio = True

    if source == 'generator':

        # Signal parameters
        fs = 48000
        duration = 2 

        # Channel 1 (X)
        f1 = 440
        A1 = 0.1
        phi1 = 0

        # Channel 2 (Y)
        f2 = 441
        A2 = 0.1
        phi2 = 0

        # Time vector
        t = np.arange(0, duration, 1/fs)

        # Generate signals
        x = sine_wave(t, f1, A1, phi1)
        y = sine_wave(t, f2, A2, phi2)

    elif source == 'file':

        # Load audio file
        x, y, fs = load_audio("music.wav")

    else:
        raise ValueError("Invalid source. Choose 'generator' or 'file'.")

    # Send signals to oscilloscope
    oscilloscope(x, fs, y, mode=mode, play_audio=play_audio)


if __name__ == "__main__":
    main()
