# Python Oscilloscope

A Python-based digital oscilloscope developed to explore signal
processing, audio visualization and oscilloscope art.

The project combines a configurable signal generator with a
dual-channel oscilloscope capable of visualizing generated signals
and imported audio files in both the time domain and XY mode.

The long-term goal is to create geometric figures using audio
signals and reproduce them on a physical oscilloscope through
stereo audio output.

## Features

### Signal Generator

- Sinusoidal signal generation
- Independent dual-channel configuration
- Adjustable frequency, amplitude and phase
- Configurable sampling frequency and duration
- Stereo audio playback

### Digital Oscilloscope

- Real-time waveform visualization during playback
- Single-channel and dual-channel support
- Time-domain visualization
- XY mode
- Configurable time per division
- Configurable amplitude per division
- Rising and falling edge triggering
- Adjustable trigger level

### Audio Loader

- WAV file import
- Mono and stereo audio support
- Automatic sampling frequency detection
- Visualization of imported audio signals
- Optional audio playback

## Theory of Operation

### Signal Generation

Each sinusoidal signal is generated using:

$$
x(t) = A \sin(2\pi ft + \phi)
$$

Where:

| Parameter | Description | Unit |
|-----------|-------------|------|
| $A$ | Amplitude | Normalized amplitude |
| $f$ | Frequency | Hz |
| $t$ | Time | s |
| $\phi$ | Phase offset | rad |

### Time Domain

In time-domain mode, signal amplitude is plotted as a function
of time.

A configurable trigger detects level crossings to stabilize
the displayed waveform for periodic signals.

The displayed time window is determined by:

$$
T_{window} = T_{div} \cdot N_{div}
$$

### XY Mode

In XY mode, two independent signals control the horizontal
and vertical positions of the displayed trace.

$$
x(t) = A_1 \sin(2\pi f_1 t + \phi_1)
$$

$$
y(t) = A_2 \sin(2\pi f_2 t + \phi_2)
$$

Different frequency ratios and phase offsets produce geometric
patterns known as Lissajous figures.

Assuming equal, non-zero amplitudes:

| Frequency ratio (X:Y) | Phase offset (Y relative to X) | Result |
|------------------------|--------------------------------|--------|
| 1:1 | 0° | Diagonal line |
| 1:1 | 45° | Ellipse |
| 1:1 | 90° | Circle |
| 1:1 | 180° | Inverted diagonal line |
| 1:2 | 0° | Horizontal figure eight |
| 2:1 | 0° | Vertical figure eight |
| 2:3 | 0° | Lissajous figure |

## Project Structure

| File | Description |
|------|-------------|
| `main.py` | Main entry point and signal configuration |
| `signal_generator.py` | Sinusoidal signal generation |
| `oscilloscope.py` | Signal visualization and triggering |
| `audio_loader.py` | Audio file loading and channel extraction |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Git exclusion rules |

## Installation

Clone the repository:

```bash
git clone https://github.com/OliverLP99/python-oscilloscope.git
cd python-oscilloscope
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

The application is currently configured directly in `main.py`.

### General Settings

```python
source = 'generator'
mode = 'xy'
play_audio = True
```

| Parameter | Options | Description |
|-----------|---------|-------------|
| `source` | `'generator'`, `'file'` | Signal source |
| `mode` | `'time'`, `'xy'` | Visualization mode |
| `play_audio` | `True`, `False` | Enable audio playback |

### Signal Generator Configuration

Example configuration for generating a circle in XY mode:

```python
fs = 48000
duration = 2

# Channel 1 (X)
f1 = 440
A1 = 0.1
phi1 = 0

# Channel 2 (Y)
f2 = 440
A2 = 0.1
phi2 = np.pi / 2
```

### Audio File Input

Set the signal source to:

```python
source = 'file'
```

Specify the audio file in the file-loading section:

```python
x, y, fs = load_audio("music.wav")
```

XY mode requires two channels. Use a stereo audio file when
operating in this mode.

### Oscilloscope Configuration

Display and trigger settings can be adjusted in `oscilloscope.py`.

```python
# Horizontal settings
time_per_div = 0.001
horizontal_divs = 10

# Vertical settings
amplitude_per_div = 0.05
vertical_divs = 8

# Trigger settings
trigger_level = 0
trigger_edge = 'rising'
```

## Technologies

| Technology | Application |
|------------|-------------|
| Python | Application development |
| NumPy | Numerical computation and signal generation |
| Matplotlib | Waveform visualization |
| Sounddevice | Audio playback |

## Roadmap

### Phase 1 - Signal Generation

- [x] Sinusoidal signal generation
- [x] Configurable signal parameters
- [x] Audio playback
- [x] Dual-channel signal generation

### Phase 2 - Digital Oscilloscope

- [x] Time-domain visualization
- [x] Configurable display scaling
- [x] Trigger level and edge detection
- [x] Dual-channel visualization
- [x] XY mode
- [x] Lissajous figures
- [x] Real-time visualization during playback

### Phase 3 - Audio Integration

- [x] WAV file loading
- [x] Mono and stereo support
- [x] Audio playback and visualization
- [x] Centralized application entry point

### Phase 4 - Graphical User Interface

- [ ] Oscilloscope-inspired interface
- [ ] Interactive signal generator controls
- [ ] Interactive time and amplitude scaling
- [ ] Interactive trigger controls
- [ ] Audio file selection
- [ ] Start and stop controls

### Phase 5 - Oscilloscope Art

- [ ] Geometric shape generation
- [ ] Parametric curve generation
- [ ] Audio-based vector drawing
- [ ] Animated XY patterns
- [ ] Stereo WAV export

### Phase 6 - Hardware Integration

- [ ] Physical oscilloscope integration
- [ ] Stereo output calibration
- [ ] Hardware validation

## Author

**Oliver Pedersen**

Electrical Engineering Student  
Technical University of Denmark (DTU)

## Project Status

Under active development.