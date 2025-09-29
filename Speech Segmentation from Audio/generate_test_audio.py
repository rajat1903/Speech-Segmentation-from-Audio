import numpy as np
import scipy.io.wavfile as wavfile
import os

# Function to generate a simple test audio file with speech-like segments and silence
def generate_test_audio(file_path='test_audio.wav', duration=10):
    """
    Generates a test audio file with speech-like segments and silence.
    This is useful for testing the speech segmentation script.
    
    Args:
        file_path: Path to save the generated audio file
        duration: Total duration of the audio in seconds
    """
    # Parameters
    sample_rate = 16000  # 16kHz sample rate
    amplitude = 0.5  # Audio amplitude (0 to 1)
    
    # Create time array
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    
    # Initialize audio data
    audio_data = np.zeros_like(t)
    
    # Generate speech-like segments (we'll use sine waves of varying frequencies)
    # Segment 1: 1-2 seconds
    segment1_mask = (t >= 1) & (t < 2)
    audio_data[segment1_mask] = amplitude * np.sin(2 * np.pi * 440 * t[segment1_mask])  # 440Hz tone
    
    # Segment 2: 3.5-5 seconds
    segment2_mask = (t >= 3.5) & (t < 5)
    audio_data[segment2_mask] = amplitude * np.sin(2 * np.pi * 550 * t[segment2_mask])  # 550Hz tone
    
    # Segment 3: 7-8.5 seconds
    segment3_mask = (t >= 7) & (t < 8.5)
    # Create a more complex waveform for this segment
    audio_data[segment3_mask] = amplitude * (
        np.sin(2 * np.pi * 330 * t[segment3_mask]) + 
        0.5 * np.sin(2 * np.pi * 660 * t[segment3_mask])
    )
    
    # Convert to 16-bit PCM format
    audio_data_int16 = np.int16(audio_data * 32767)
    
    # Save as WAV file
    wavfile.write(file_path, sample_rate, audio_data_int16)
    
    print(f"Test audio file generated successfully at {file_path}")
    print(f"The file contains 3 speech-like segments:")
    print(f"  1. 1-2 seconds: 440Hz tone")
    print(f"  2. 3.5-5 seconds: 550Hz tone")
    print(f"  3. 7-8.5 seconds: Complex waveform")
    print(f"Use this file to test the speech segmentation script:")
    print(f"  python speech_segmentation.py {file_path}")

if __name__ == "__main__":
    generate_test_audio()