import soundfile as sf


def load_audio(filepath):

    # Read audio file
    data, fs = sf.read(filepath)

    # Mono
    if data.ndim == 1:
        x = data
        y = None

    # Stereo
    elif data.ndim == 2 and data.shape[1] == 2:
        x = data[:, 0]
        y = data[:, 1]

    else:
        raise ValueError("Only mono and stereo audio files are supported.")

    return x, y, fs

if __name__ == "__main__":

    x, y, fs = load_audio("audio/M1F1-int12WE-AFsp.wav")

    print(x.shape)

    if y is not None:
        print(y.shape)

    print(fs)
