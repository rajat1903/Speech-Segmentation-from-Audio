from speech_segmentation import SpeechSegmenter

# Example of how to use the SpeechSegmenter class programmatically

def main():
    # Path to your input file (can be audio or video)
    input_file = "path/to/your/file.mp4"
    
    # Create a SpeechSegmenter instance
    segmenter = SpeechSegmenter(
        input_file_path=input_file,
        output_dir="speech_segments"
    )
    
    # Step 1: Extract audio from the input file
    try:
        segmenter.extract_audio()
    except Exception as e:
        print(f"Error during audio extraction: {str(e)}")
        return
    
    # Step 2: Detect speech segments
    try:
        # You can adjust these parameters to fine-tune speech detection
        segmenter.detect_speech_segments(
            threshold=0.02,    # Energy threshold for speech detection
            min_length=0.5,    # Minimum length of speech segment in seconds
            padding=0.2        # Padding around detected segments in seconds
        )
    except Exception as e:
        print(f"Error during speech detection: {str(e)}")
        return
    
    # Step 3: Segment and export audio clips
    try:
        segmenter.segment_and_export()
    except Exception as e:
        print(f"Error during segmentation and export: {str(e)}")
        return
    
    print("Speech segmentation completed successfully!")
    print(f"Detected {len(segmenter.speech_segments)} speech segments")
    
    # You can access the detected speech segments directly
    print("Speech segments:")
    for i, segment in enumerate(segmenter.speech_segments):
        print(f"  Segment {i+1}: start={segment['start']}s, end={segment['end']}s")

if __name__ == "__main__":
    main()