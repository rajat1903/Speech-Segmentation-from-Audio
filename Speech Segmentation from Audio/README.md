# Speech Segmentation from Audio

This project provides a Python script to process audio or video files and segment them into smaller clips based on speech activity detection.

## Note About Assignment Video

The original assignment URL (https://filebin.net/1ycdsglo8k2szpj8) returns a 404 error. You can either:
1. Use your own audio or video file to test the script, or
2. Generate a test audio file using the provided script:
   ```bash
   python generate_test_audio.py
   ```
   This will create a test audio file with 3 speech-like segments at specific timestamps.

## Table of Contents
- [Dependencies](#dependencies)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Output](#output)

## Dependencies
- Python 3.7+
- pydub
- numpy
- scipy
- librosa
- ffmpeg-python
- ffmpeg (system dependency)

## Installation

1. Clone this repository or download the files to your local machine.

2. Install the required Python packages:
```bash
pip install -r requirements.txt
```

3. Install ffmpeg on your system:
   - **Windows**: Download from [FFmpeg website](https://ffmpeg.org/download.html) and add to PATH
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

## Usage

1. Ensure you have your input audio or video file ready.

2. Run the script with your input file:
```bash
python speech_segmentation.py path/to/your/file.mp4
```

3. You can also specify optional parameters:
```bash
python speech_segmentation.py path/to/your/file.mp4 --output_dir segments --threshold 0.02 --min_length 0.5 --padding 0.2
```

### Command Line Arguments
- `input_file`: Path to the input audio or video file (required)
- `--output_dir`: Directory to save the segmented audio clips (default: 'segments')
- `--threshold`: Energy threshold for speech detection (default: 0.02)
- `--min_length`: Minimum length of speech segment in seconds (default: 0.5)
- `--padding`: Padding around detected segments in seconds (default: 0.2)

## How It Works

The script performs the following steps:

1. **Extract Audio**: If the input is a video file, it extracts the audio track. For audio files, it converts them to a standard format (mono, 16 kHz sample rate, 16-bit PCM).

2. **Detect Speech Segments**: It analyzes the audio to identify timestamps where speech occurs using energy-based thresholding. Speech is typically characterized by higher energy levels compared to silence or background noise.

3. **Segment and Export**: Using the detected speech timestamps, it splits the original audio into smaller segments and saves each segment as an individual audio file.

## Output

After running the script, you will get:

1. **Extracted audio file** (if input was a video)
2. **JSON file** (`speech_segments.json`) containing detected speech timestamps
3. **Folder with segmented audio clips** named `segment_01.wav`, `segment_02.wav`, etc.