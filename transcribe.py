import static_ffmpeg
static_ffmpeg.add_paths()
import whisper
import os
import sys

def get_video_files():
    supported_extensions = ('.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv')
    current_dir = os.path.dirname(os.path.abspath(__file__))
    video_files = []
    for root, dirs, files in os.walk(current_dir):
        for file in files:
            if file.lower().endswith(supported_extensions):
                rel_path = os.path.relpath(os.path.join(root, file), current_dir)
                video_files.append(rel_path)
    return sorted(video_files)

def transcribe_video(file_path, model_size="small"):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return

    base_name, _ = os.path.splitext(file_path)
    output_txt_path = f"{base_name}_transcript.txt"
    output_srt_path = f"{base_name}_transcript.srt"

    print(f"Target video file: {file_path}")
    print(f"Loading Whisper '{model_size}' model (approx 460MB download for 'small' if not cached)...")
    try:
        model = whisper.load_model(model_size)
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    print("Model loaded successfully.")
    print("Starting transcription... (this will print segments with timestamps)")
    result = model.transcribe(file_path, language="vi", verbose=True)

    print("\nWriting transcript to text file...")
    with open(output_txt_path, 'w', encoding='utf-8') as f:
        f.write(result['text'])
    print(f"Text file saved to: {output_txt_path}")

    print("Writing transcript to SRT file...")
    def format_time(seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

    with open(output_srt_path, 'w', encoding='utf-8') as f:
        for idx, segment in enumerate(result['segments'], start=1):
            start = format_time(segment['start'])
            end = format_time(segment['end'])
            text = segment['text'].strip()
            f.write(f"{idx}\n{start} --> {end}\n{text}\n\n")
    print(f"SRT file saved to: {output_srt_path}")
    print("Transcription complete!")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 1. Parse CLI arguments
    if len(sys.argv) > 1:
        video_path = sys.argv[1]
        if not os.path.isabs(video_path):
            video_path = os.path.join(current_dir, video_path)
        
        model_size = "small"
        if len(sys.argv) > 2:
            model_size = sys.argv[2]
            
        transcribe_video(video_path, model_size)
    else:
        # 2. Interactive selection
        videos = get_video_files()
        if not videos:
            print(f"No video files found in directory: {current_dir}")
            print("Usage: python3 transcribe.py <video_file> [model_size]")
            sys.exit(1)
        
        if len(videos) == 1:
            selected_video = videos[0]
            print(f"Found exactly one video: {selected_video}")
        else:
            print("Available videos in directory:")
            for idx, vid in enumerate(videos, 1):
                print(f"[{idx}] {vid}")
            
            try:
                choice = int(input(f"Select a video to transcribe (1-{len(videos)}): "))
                if choice < 1 or choice > len(videos):
                    raise ValueError
                selected_video = videos[choice - 1]
            except (ValueError, IndexError):
                print("Invalid selection. Exiting.")
                sys.exit(1)

        try:
            model_input = input("Enter Whisper model size (tiny, base, small, medium, large) [default: small]: ").strip()
            model_size = model_input if model_input else "small"
        except ValueError:
            model_size = "small"

        video_full_path = os.path.join(current_dir, selected_video)
        transcribe_video(video_full_path, model_size)
