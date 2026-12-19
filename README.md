<div align="center">

# NeuralBeat 1.0.1

<!-- aegean:media:start -->
<p align="center"><img src="assets/social-preview.png" alt="NeuralBeat social preview" width="100%"></p>
<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a> <a href="https://github.com/AegeanWorks/AIKit"><img src="https://img.shields.io/badge/AIKit-integrated-6f42c1" alt="AIKit Integrated"></a></p>
<!-- aegean:media:end -->


**The Ultimate Neuro-Acoustic Desktop Application**

*A scientifically verified, local-first binaural beat, monaural beat, and isochronic tone generator.*

</div>


<div align="left">
</div>

---

## ⚡ 30-Second Cold-Start Quick Reference

- **Runtime Prerequisites**: Python 3.10+ with Tk support, plus the packages in `requirements.txt`
- **Canonical Regression Shield Gate**:
  ```bash
  python -m pytest tests
  ```
  Install the dev dependencies first: `pip install -r requirements-dev.txt`.

### 🛠️ AIKit Commands (run from the AIKit folder)

| Role | Command |
|---|---|
| Status, task and gates | `aikit status neuralbeat` |
| Phase 4: every gate | `aikit check neuralbeat` |
| Resume an interrupted task | `aikit resume neuralbeat` |

---

## 🚀 What's New in 1.0.1

- **Redesigned dark interface**: in-window menubar, preset library and manager, two-column brainwave guide, softened card chrome, and clearer section grouping.
- **Clearer control states**: idle Stop and built-in preset Delete are disabled; Visual Mode unlocks only during playback; ramp fields dim when the ramp is off.
- **Better feedback**: loading a preset no longer gets overwritten by the idle status loop, the oscilloscope clears when playback stops, and keyboard focus/menu access is improved.
- **Apache 2.0**: NeuralBeat is now licensed under the Apache License, Version 2.0; commercial use is permitted under the same terms.
- **Verified**: 198 tests pass and 5/5 AIKit gates pass.

---

## 📦 What's Inside

```text
NeuralBeat/
├── .aikit/                    <- ledger, decisions and project guidelines
├── .github/                   <- repository metadata
├── screenshots/               <- UI screenshots used by this README
├── tests/                     <- pytest regression suite
├── .gitignore
├── LICENSE
├── LICENSES/                 <- REUSE license texts
├── REUSE.toml                <- Machine-readable SPDX metadata
├── README.md
├── assets/
├── COMMERCIAL.md
├── presets.py
├── requirements.txt
├── requirements-dev.txt
├── run_tests.py
├── SourceCode.py
├── start_neuralbeat.bat       <- one-click starter (Windows)
├── start_neuralbeat.sh        <- one-click starter (macOS / Linux)
├── visual.py                  <- strobe visual mode core (pure stdlib)
└── verification.py
```

---

## 🌟 Why NeuralBeat?

**NeuralBeat** is a precision-engineered desktop application for generating audio tones. Whether you're interested in meditation, focus enhancement, or audio experimentation, NeuralBeat provides the tools you need.

### What Makes NeuralBeat Different?

- 🎯 **Scientific Precision**: Every tone is mathematically generated with clinical-grade accuracy
- 🔒 **100% Private**: No internet, no accounts, no tracking - everything runs locally on your machine
- 🎨 **Fully Customizable**: Multiple waveforms, themes, and advanced controls
- 🧪 **Scientifically Verified**: Built-in verification system ensures exact frequency output
- 🚀 **Modern Experience**: Beautiful UI with real-time visualization

---

## 🧠 The Science of Brainwave Entrainment

> **Disclaimer**: The following information is for educational purposes only. Brainwave entrainment effects vary from person to person and is not intended to diagnose, treat, cure, or prevent any disease. Please consult your healthcare provider before using audio entrainment tools, especially if you have medical conditions.

Your brain produces electrical waves at different frequencies depending on your mental state. By exposing your brain to specific sound frequencies, you can encourage it to match or "entrain" to desired brainwave patterns. This is the principle behind neuro-acoustic stimulation.

### The Five Main Brainwave States

| State | Frequency | Characteristics | Common Uses |
|-------|-----------|----------------|-------------|
| **Delta** | 0.5 - 4 Hz | Deep, dreamless sleep | Rest, relaxation |
| **Theta** | 4 - 8 Hz | Light sleep, deep relaxation | Meditation, creativity |
| **Alpha** | 8 - 12 Hz | Calm, relaxed focus | Stress relief, calm |
| **Beta** | 12 - 30 Hz | Active thinking, alertness | Focus, concentration |
| **Gamma** | 30 - 80 Hz | Peak cognition | Learning, memory |

---

## 🔊 Understanding Beat Types

### Binaural Beats
Binaural beats are perhaps the most well-known form of brainwave entrainment. When two slightly different frequencies are played simultaneously - one in each ear - your brain perceives a third tone, known as the "binaural beat," at the mathematical difference between the two frequencies.

**Example**: 
- Left Ear: 432 Hz
- Right Ear: 440 Hz
- Perceived Beat: 8 Hz (Alpha state)

**How It Works**: Your brain processes the phase difference between the two tones and naturally synchronizes to the beat frequency. This phenomenon is called **frequency following response (FFR)**.

**Requirements**: Stereo headphones are essential for binaural beats to work properly, as the two ears must receive different frequencies.

**Advantages**:
- Very precise frequency targeting
- Well-researched and documented effects
- Subtle and comfortable listening experience

---

### Monaural Beats
Monaural beats are created by physically mixing two different frequencies into a single mono signal before the sound reaches your ears. The beating effect happens in the air itself, not within the brain.

**How It Works**: When two sine waves of different frequencies are combined, they create an interference pattern that pulses at the difference frequency. This pulsing is literally present in the sound wave itself.

**Requirements**: Can be used with speakers or headphones, making them more versatile than binaural beats.

**Advantages**:
- Works with speakers (no headphones required)
- Some users find them more effective than binaural beats
- Better for group sessions or meditation classes

---

### Isochronic Tones
Isochronic tones represent the most recent advancement in brainwave entrainment technology. They consist of a single tone that rhythmically turns on and off at regular intervals, creating sharp, distinct pulses.

**How It Works**: A carrier tone (the pitch you hear) is amplitude-modulated to turn on and off at the desired brainwave frequency. For example, a 528 Hz tone that pulses 10 times per second creates a 10 Hz isochronic tone.

**Requirements**: Works with both headphones and speakers, offering maximum flexibility.

**Advantages**:
- Most intense form of entrainment
- Works with or without headphones
- Fastest acting - often produces results in minutes
- No stereo separation required

---

## ✨ Key Features

### 🎵 Three Beat Modes
- **Binaural Beats**: Classic stereo brainwave entrainment
- **Monaural Beats**: Mono signal for speaker use
- **Isochronic Tones**: Rhythmic pulses for maximum effectiveness

### 🔊 Precise Audio Engine
- Generate mathematically accurate tones with **clinical-grade precision**
- Support for multiple waveforms:
  - **Sine**: Pure, smooth tones - ideal for beginners
  - **Square**: Rich harmonics - for deeper entrainment
  - **Sawtooth**: Bright, buzzy - for intense stimulation
  - **Triangle**: Soft, mellow - for gentle relaxation
- Phase-continuous frequency transitions (no clicks or pops)

### 📈 Advanced Ramp Control
- Gradually transition from one brainwave state to another
- Set custom start and end beat frequencies
- Configure duration from 0.5 to 120 minutes
- Perfect for guided meditation sessions
- Smooth, linear frequency interpolation

### 🌊 Background Noise Generator
- Mix in ambient noise to mask external distractions:
  - **White Noise**: Full spectrum - great for concentration
  - **Pink Noise**: Softer, balanced - perfect for relaxation
  - **Brown Noise**: Deep, rumbling - excellent for sleep
- Independent volume control (0-100%)

### 📊 Real-time Oscilloscope
- Pop-out visualizer window
- Live waveform display
- Customizable color palettes (multiple themes)
- Merged/Split view toggle
- Perfect for understanding what you're listening to

### 💾 Full Preset Management
- Built-in presets for all common brainwave frequencies
- Create custom presets with your favorite settings
- Save unlimited personal presets
- Quick one-click access to favorite configurations

### 💿 High-Quality WAV Export
- Save sessions as lossless WAV files
- Background thread processing (UI stays responsive)
- Progress bar for long exports
- Perfect for creating personalized meditation recordings

### 🎨 Modern, Themeable UI
- Three built-in themes:
  - Darkly and Superhero (dark), Flatly (light)
- Easy theme switching via Settings menu

### 🔆 Visual Strobe Mode
- Full-screen strobe locked to the audio pulse phase, not the system clock
- Honest screen gate: only rhythms the measured refresh can actually emit
  (exact divisor frames, time-tight periodic windows, opt-in experimental harmonic)
- Screen calibration (~2 s) measures the real refresh rate and stores it in the
  visual section of `~/.neuralbeat/config.json`
- Photosensitive-epilepsy warning and explicit consent before first use;
  comfortable (default) or bright intensity; exit with any key or click
- Consent is revocable at any time via Settings > Visual > "Revoke
  photosensitive consent"; the warning is shown again before the next use
- Available from the bottom-bar Visual mode button while audio is playing

### 🧪 Scientifically Verified
- Built-in `--debug` mode for self-testing
- FFT frequency analysis
- Amplitude safety checks
- DC offset verification
- Stereo separation validation

---

## 🎵 Built-in Presets

### Binaural Beats / Monaural Beats

| Preset Name | Beat Frequency | Carrier Frequency | Brainwave State |
|-------------|----------------|-------------------|------------------|
| 6 Hz @ 528 Hz Carrier | 6 Hz | 528 Hz | Theta |
| 6 Hz @ 432 Hz Carrier | 6 Hz | 432 Hz | Theta |
| 16 Hz @ 528 Hz Carrier | 16 Hz | 528 Hz | Beta |
| 16 Hz @ 432 Hz Carrier | 16 Hz | 432 Hz | Beta |
| 40 Hz @ 528 Hz Carrier | 40 Hz | 528 Hz | Gamma |
| 40 Hz @ 438 Hz Carrier | 40 Hz | 438 Hz | Gamma |

### Isochronic Tones

| Preset Name | Pulse Rate | Carrier Tone | Brainwave State |
|-------------|------------|--------------|------------------|
| 4 Hz Pulse @ 432 Hz | 4 Hz | 432 Hz | Theta |
| 8 Hz Pulse @ 432 Hz | 8 Hz | 432 Hz | Alpha |
| 16 Hz Pulse @ 432 Hz | 16 Hz | 432 Hz | Beta |
| 40 Hz Pulse @ 432 Hz | 40 Hz | 432 Hz | Gamma |

---

## ⚡ One-Click Start

No terminal steps needed. Double-click the launcher for your platform in the
project folder:

| Platform | Launcher |
|---|---|
| Windows | `start_neuralbeat.bat` (double-click) |
| macOS / Linux | `start_neuralbeat.sh` (double-click → Run, or `./start_neuralbeat.sh`) |

The first run creates an isolated `.venv`, installs the dependencies from
`requirements.txt` (internet needed once) and starts NeuralBeat. Later runs
start instantly using the same environment.

If anything fails, the launcher prints a short `Why:`/`Fix:` message naming
the exact remedy (e.g. installing Python 3.10+, or `python3-venv` on
Debian/Ubuntu). You can still follow the manual steps below.

---

## 🛠 Prerequisites

- **Python 3.10 or higher**
- **Operating System**: Windows, macOS, or Linux
- **Audio Output**: Built-in sound card or external audio interface
- **System Audio Libraries**:
  - **Linux**: `libportaudio2` and Tk support (`sudo apt install libportaudio2 python3-tk`)
  - **Windows/macOS**: Usually included with the `sounddevice` Python package (reinstall Python with "tcl/tk and IDLE" if `tkinter` is missing)

---

## 📦 Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/AegeanWorks/NeuralBeat.git
cd NeuralBeat
```

### Step 2: Create a Virtual Environment (Recommended)
This keeps dependencies isolated from your system Python:

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run NeuralBeat
```bash
python SourceCode.py
```

---

## 🚀 Usage Guide

### Quick Start

1. **Launch the Application**
   ```bash
   python SourceCode.py
   ```

2. **Select Your Beat Type**
   - Click "Binaural Beat", "Monaural Beat", or "Isochronic Tone" in the Beat Type section

3. **Configure Frequencies**
   
   **For Binaural/Monaural Beats:**
   - Set Left Ear Frequency (e.g., 432 Hz)
   - Set Right Ear Frequency (e.g., 440 Hz for 8 Hz beat)
   
   **For Isochronic Tones:**
   - Set Pulse Rate (brainwave frequency: 6-40 Hz)
   - Set Carrier Tone (the pitch you hear: 20-20000 Hz)

4. **Adjust Volume**
   - Use the Volume sliders for each ear/channel

5. **Choose Your Waveform**
   - Select Sine, Square, Sawtooth, or Triangle

6. **Optional: Add Background Noise**
   - Select noise type (White, Pink, or Brown)
   - Adjust noise volume

7. **Optional: Enable Ramp**
   - Check "Enable Ramp"
   - Set Start Beat and End Beat frequencies
   - Set duration in minutes

8. **Click "Generate Beat"** to start!

---

<p align="center">
  <img src="screenshots/ui_main.png" width="800" alt="NeuralBeat - Main UI">
</p>

---

### Advanced Features

#### Creating Custom Presets
1. Configure your desired settings
2. In the "Create / Remove Preset" section, enter a name
3. Select the preset type from the dropdown
4. Click "Save Current Frequencies as Preset"

#### Using the Oscilloscope
1. The oscilloscope window opens automatically
2. Use the Settings menu to change colors
3. Toggle "Merge Waves" to overlay or split channels
4. Close the window when done

---

## 🔬 Scientific Verification

NeuralBeat includes a comprehensive verification system to ensure mathematical accuracy.

### Verification Methodology

The `--debug` report validates a generated signal against these criteria:

1. **FFT Frequency Accuracy**
   - Fast Fourier Transform analysis with zero-padding for high resolution
   - Verifies dominant peak matches target frequency within ±0.1 Hz tolerance
   - For binaural: checks both left (Carrier - Beat/2) and right (Carrier + Beat/2)

2. **Amplitude Safety**
   - Clipping Check: no sample exceeds 1.0 amplitude
   - NaN Check: no NaN samples
   - Silence Check: a near-silent generator output is reported as an error
   - The tanh soft limiter and a look-ahead peak scaler keep the output bounded

3. **DC Offset**
   - Ensures mean amplitude is approximately 0.0
   - Prevents speaker damage and dynamic range loss

4. **Stereo Separation**
   - Calculates correlation coefficient between channels
   - For binaural beats: correlation must be low (channels are distinct)
   - Ensures true stereo generation, not dual-mono

5. **Phase Continuity**
   - Phase-continuous by construction (cumulative phase summation, not absolute time)
   - The automated debug report does not run a discontinuity test

6. **Export Integrity**
   - Exercises the real streaming WAV export path (RIFF header, streamed float32 blocks, tail fade)
   - Reads the file back and compares samples to an in-memory reference within `1e-4` tolerance
   - It verifies sample equivalence, not bit-identical bytes

### Running Verification Tests

```bash
python SourceCode.py --debug
```

This generates a 1-second test signal and prints a full scientific report including:
- Measured frequencies (left and right channels)
- Amplitude levels
- Signal health metrics
- FFT analysis results

---

## 🏗 Technical Architecture

### DSP Engine

NeuralBeat uses professional-grade digital signal processing:

**Core Formula**:
```
A(t) = sin(2π · f · t + φ)
```

**Phase Accumulation**:
Instead of using absolute time calculations (`t * f`), NeuralBeat uses cumulative phase summation. This ensures **phase continuity** when frequency changes dynamically, preventing clicks, pops, or artifacts during ramp transitions.

**Precision**:
- Internal DSP: float64 (for time accumulation)
- Audio buffer: float32 (for performance)

### Audio Pipeline

```
User Input → AudioConfig Dataclass
        ↓
BinauralGenerator / MonauralGenerator / IsochronicGenerator
        ↓
Audio Block Generation (100ms chunks)
        ↓
Post-Processing:
  ├── Ramp Interpolation (if enabled)
  ├── Noise Mixing (White/Pink/Brown)
  ├── Soft Limiting (tanh)
  └── Fade In/Out (20ms)
        ↓
Output:
  ├── Live: sounddevice (PortAudio)
  └── Export: scipy.io.wavfile
```

### Code Structure

- **SourceCode.py**: Main application and UI
- **visual.py**: Screen capability gate, frame patterns, calibration stats and the audio-anchored strobe scheduler
- **presets.py**: Built-in frequency presets
- **verification.py**: Scientific validation module

---

## 🎨 Available Themes

NeuralBeat supports 3 visual themes through ttkbootstrap:

| Theme | Type | Description |
|-------|------|-------------|
| Darkly | Dark | Flat, approachable dark theme |
| Superhero | Dark | Bold, comic-inspired dark theme |
| Flatly | Light | Clean, flat light theme |

Switch themes via the Settings menu.

---

## ⚕️ Disclaimer

The information provided in this document about brainwave frequencies and their potential effects is for informational purposes only. NeuralBeat is an audio generation tool and does not make any health claims.

**Important Notes**:
- Brainwave entrainment may not work for everyone
- Results vary from person to person
- If you have any medical conditions, epilepsy, or are pregnant, please **consult your doctor** before using audio entrainment tools
- Do not use while driving or operating machinery
- Use at your own risk

---

## ❓ Frequently Asked Questions

### Do I need headphones?

It depends on the beat type:
- **Binaural Beats**: Yes, stereo headphones are required
- **Monaural Beats**: No, works with speakers or headphones
- **Isochronic Tones**: No, works with speakers or headphones

### How long does it take to work?

Many users report feeling effects within 5-10 minutes of listening. However, the frequency following response varies from person to person. Regular use over time typically produces more consistent results.

### Is it safe?

NeuralBeat generates tones within standard audio frequencies (20-20,000 Hz for carrier tones, 0.1-100 Hz for beat frequencies). The volume is controlled by you and default settings are conservative.

**Important**: Do not use at excessively high volumes. If you experience any discomfort, stop using immediately. Consult your doctor if you have concerns.

### Can I use it while sleeping?

Some users prefer to listen while resting. Use a sleep timer on your media player and keep the volume at a comfortable level.

### Does it work with speakers?

Only for Monaural Beats and Isochronic Tones. Binaural Beats specifically require stereo headphones to create the different frequencies in each ear.

### Can I create my own frequencies?

Absolutely! NeuralBeat allows complete customization of all parameters. You can create presets for any frequency combination.

---

## 🔒 Privacy & Philosophy

NeuralBeat is built on a foundation of user trust and privacy:

- ❌ No Telemetry
- ❌ No Analytics  
- ❌ No Internet Usage
- ❌ No Cloud Storage
- ❌ No Subscriptions
- ❌ No Background Services
- ❌ No Account Required

**Your data never leaves your machine.** NeuralBeat is a fully offline, local application. Your frequency settings, presets, and usage patterns remain completely private.

---

<!-- aegean:brand-assets:start -->
## 🎨 Brand Assets

> **AI-Generated Brand Artwork.** The banner and logo are **AI-generated brand assets**. They are illustrative and may not literally depict every feature or the full project scope.
<!-- aegean:brand-assets:end -->

## 📜 License

Licensed under the [Apache License, Version 2.0](LICENSE). Commercial use is permitted under the same terms; see [COMMERCIAL.md](COMMERCIAL.md).

## 🤝 Connect

- **Twitter**: [@Aegean_E](https://twitter.com/@Aegean_E)
- **YouTube**: [Aegean_E](https://youtube.com/@Aegean_E)

---

## 🙏 Acknowledgments

Thank you for using NeuralBeat. This project was created with the goal of making neuro-acoustic technology accessible to everyone.

<!-- aegean:screenshots:start -->
## Screenshots

<a href="https://github.com/AegeanWorks/NeuralBeat/releases/tag/1.0.1"><img src="assets/screenshots/2026-12-19-main.png" alt="NeuralBeat 1.0.1 main window"></a>

*NeuralBeat 1.0.1 · 2026-12-19 · window 1016x769 · full app via PrintWindow*
<!-- aegean:screenshots:end -->
