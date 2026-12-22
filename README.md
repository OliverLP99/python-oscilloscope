# Python Oscilloscope

A Python-based digital oscilloscope projcet exploring signal generation, audio processing, waveform visualization and oscilloscope art.

The goal is to generate and visualize audio signals in both the time domain and XY mode, eventually allowing signals to be displayed on a physical oscilloscope through a computer's audio output. 

## Features

- Sine wave generation
- Configurable frequency, amplitude and phase
- Audio playback
- Time-domain waveform visualization 

## Installation

Clone the repository:

```bash
git clone  https://github.com/OliverLP99/python-oscilloscope.git
cd python-oscilloscope
```

Create a virtual enviroment:

```bash
python -m venv .venv
```

Activate the virtual enviroment (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the signal generator:

```bash 
python signal_generator.py
```

The script generates a sine wave, plays the audio and displays the waveform using Matplotlib.

## Roadmap
- [x] Sine wave generator
- [x] Audio playback
- [x] Basic waveform visualization
- [ ] Digital oscilloscope
- [ ] Real-time waveform visualization
- [ ] Dual-channel signal generation
- [ ] XY mode
- [ ] Lissajous figures
- [ ] Oscilloscope art
- [ ] Physical oscilloscope integration

## Technologies

- Python
- Numpy
- Matplotlib
- Sounddevice

## Author
Oliver Pedersen