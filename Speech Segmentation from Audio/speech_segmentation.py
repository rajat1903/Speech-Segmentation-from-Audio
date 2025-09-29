import os
import json
import numpy as np
import librosa
import ffmpeg
from pydub import AudioSegment
from scipy.io import wavfile

class SpeechSegmenter:
    def __init__(self, input_file_path, output_dir='segments'):
        self.input_file_path = input_file_path
        self.output_dir = output_dir
        self.audio_path = None
        self.speech_segments = []
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
    
    def extract_audio(self):
        """Extract audio from video file or convert to standard format"""
        # Check if input is a video file
        _, ext = os.path.splitext(self.input_file_path)
        
        if ext.lower() in ['.mp4', '.avi', '.mov', '.mkv']:
            # Extract audio from video
            self.audio_path = os.path.join(os.getcwd(), 'extracted_audio.wav')
            
            print(f"Extracting audio from {self.input_file_path}...")
            try:
                ffmpeg.input(self.input_file_path).output(
                    self.audio_path, 
                    acodec='pcm_s16le',  # 16-bit PCM
                    ac=1,                 # Mono
                    ar='16k'              # 16kHz sample rate
                ).run(capture_stdout=True, capture_stderr=True)
                print(f"Audio extracted successfully to {self.audio_path}")
            except ffmpeg.Error as e:
                print(f"Error extracting audio: {e.stderr}")
                raise
        else:
            # Assume input is already audio
            # Convert to standard format if needed
            temp_path = os.path.join(os.getcwd(), 'temp_audio.wav')
            
            try:
                audio = AudioSegment.from_file(self.input_file_path)
                # Convert to mono, 16kHz, 16-bit
                audio = audio.set_channels(1)
                audio = audio.set_frame_rate(16000)
                audio.export(temp_path, format='wav')
                
                # Update audio path to the converted file
                self.audio_path = temp_path
                print(f"Audio converted to standard format: {self.audio_path}")
            except Exception as e:
                print(f"Error converting audio: {str(e)}")
                raise
    
    def detect_speech_segments(self, threshold=0.02, min_length=0.5, padding=0.2):
        """Detect speech segments using energy-based thresholding"""
        if not self.audio_path or not os.path.exists(self.audio_path):
            raise ValueError("Audio file not found. Please extract audio first.")
        
        print(f"Detecting speech segments in {self.audio_path}...")
        
        # Load audio file
        sample_rate, audio_data = wavfile.read(self.audio_path)
        
        # Normalize audio data
        audio_data = audio_data.astype(np.float32) / np.max(np.abs(audio_data))
        
        # Calculate frame length (25ms window at 16kHz)
        frame_length = int(0.025 * sample_rate)
        # Calculate hop length (10ms shift at 16kHz)
        hop_length = int(0.01 * sample_rate)
        
        # Calculate energy for each frame
        energy = np.array([
            sum(abs(audio_data[i:i+frame_length] ** 2)) 
            for i in range(0, len(audio_data) - frame_length, hop_length)
        ])
        
        # Normalize energy
        energy = energy / np.max(energy)
        
        # Create energy threshold
        is_speech = energy > threshold
        
        # Find contiguous speech segments
        in_speech = False
        start_idx = 0
        
        for i, speech_frame in enumerate(is_speech):
            if speech_frame and not in_speech:
                # Start of speech segment
                in_speech = True
                start_idx = i
            elif not speech_frame and in_speech:
                # End of speech segment
                in_speech = False
                end_idx = i
                
                # Convert frame indices to time
                start_time = (start_idx * hop_length) / sample_rate
                end_time = (end_idx * hop_length) / sample_rate
                
                # Only keep segments longer than minimum length
                if end_time - start_time >= min_length:
                    # Add padding to start and end
                    start_time = max(0, start_time - padding)
                    end_time = min(len(audio_data) / sample_rate, end_time + padding)
                    
                    self.speech_segments.append({
                        'start': round(start_time, 2),
                        'end': round(end_time, 2)
                    })
        
        # Handle case where speech ends at the end of the file
        if in_speech:
            start_time = (start_idx * hop_length) / sample_rate
            end_time = len(audio_data) / sample_rate
            
            if end_time - start_time >= min_length:
                start_time = max(0, start_time - padding)
                self.speech_segments.append({
                    'start': round(start_time, 2),
                    'end': round(end_time, 2)
                })
        
        print(f"Detected {len(self.speech_segments)} speech segments")
        
        # Save segments to JSON file
        with open(os.path.join(self.output_dir, 'speech_segments.json'), 'w') as f:
            json.dump(self.speech_segments, f, indent=2)
        
        print(f"Speech segments saved to {os.path.join(self.output_dir, 'speech_segments.json')}")
    
    def segment_and_export(self):
        """Segment audio file based on detected speech segments and export to individual files"""
        if not self.speech_segments:
            raise ValueError("No speech segments detected. Please run detect_speech_segments first.")
        
        if not self.audio_path or not os.path.exists(self.audio_path):
            raise ValueError("Audio file not found.")
        
        print(f"Segmenting audio and exporting clips to {self.output_dir}...")
        
        # Load audio file
        audio = AudioSegment.from_wav(self.audio_path)
        
        # Export each segment
        for i, segment in enumerate(self.speech_segments):
            start_ms = segment['start'] * 1000  # Convert to milliseconds
            end_ms = segment['end'] * 1000
            
            # Extract segment
            segment_audio = audio[start_ms:end_ms]
            
            # Export segment
            segment_filename = os.path.join(self.output_dir, f'segment_{i+1:02d}.wav')
            segment_audio.export(segment_filename, format='wav')
            
            print(f"Exported {segment_filename}")
        
        print(f"All {len(self.speech_segments)} segments have been exported.")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Speech Segmentation from Audio/Video')
    parser.add_argument('input_file', help='Path to the input audio or video file')
    parser.add_argument('--output_dir', default='segments', help='Directory to save the segmented audio clips')
    parser.add_argument('--threshold', type=float, default=0.02, help='Energy threshold for speech detection')
    parser.add_argument('--min_length', type=float, default=0.5, help='Minimum length of speech segment in seconds')
    parser.add_argument('--padding', type=float, default=0.2, help='Padding around detected segments in seconds')
    
    args = parser.parse_args()
    
    # Create speech segmenter instance
    segmenter = SpeechSegmenter(args.input_file, args.output_dir)
    
    # Step 1: Extract audio
    segmenter.extract_audio()
    
    # Step 2: Detect speech segments
    segmenter.detect_speech_segments(args.threshold, args.min_length, args.padding)
    
    # Step 3: Segment and export
    segmenter.segment_and_export()

if __name__ == "__main__":
    main()