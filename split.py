import static_ffmpeg
static_ffmpeg.add_paths()
import subprocess
import os
import sys
import json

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

def get_video_duration(file_path):
    cmd = [
        'ffprobe', '-v', 'quiet', 
        '-print_format', 'json', 
        '-show_format', file_path
    ]
    try:
        out = subprocess.check_output(cmd).decode()
        info = json.loads(out)
        return float(info['format']['duration'])
    except Exception as e:
        print(f"Error getting video duration: {e}")
        sys.exit(1)

def split_video(file_path, num_parts=2):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return

    duration = get_video_duration(file_path)
    part_duration = duration / num_parts
    print(f"Video: {file_path}")
    print(f"Total Duration: {duration:.2f}s (~{duration/60:.2f} mins)")
    print(f"Splitting into {num_parts} parts of {part_duration:.2f}s each...")

    base_name, ext = os.path.splitext(file_path)

    for i in range(num_parts):
        start_time = i * part_duration
        output_file = f"{base_name}_part{i+1}{ext}"
        
        # Build ffmpeg command
        # For parts after first, -ss before -i is faster and works well with -c copy
        cmd = ['ffmpeg', '-y']
        if start_time > 0:
            cmd.extend(['-ss', str(start_time)])
        cmd.extend(['-i', file_path])
        cmd.extend(['-t', str(part_duration), '-c', 'copy', output_file])

        print(f"\n--- Exporting Part {i+1}/{num_parts} to {os.path.basename(output_file)} ---")
        try:
            subprocess.run(cmd, check=True)
            print(f"Part {i+1} completed successfully.")
        except subprocess.CalledProcessError as e:
            print(f"Error exporting Part {i+1}: {e}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 1. Check command line arguments
    if len(sys.argv) > 1:
        video_path = sys.argv[1]
        # Resolve relative to current directory if not absolute
        if not os.path.isabs(video_path):
            video_path = os.path.join(current_dir, video_path)
        
        num_parts = 2
        if len(sys.argv) > 2:
            try:
                num_parts = int(sys.argv[2])
            except ValueError:
                print("Warning: Invalid number of parts, defaulting to 2.")
        
        split_video(video_path, num_parts)
    else:
        # 2. Interactive selection from directory
        videos = get_video_files()
        if not videos:
            print(f"No video files found in directory: {current_dir}")
            print("Usage: python3 split.py <video_file> [number_of_parts]")
            sys.exit(1)
        
        if len(videos) == 1:
            selected_video = videos[0]
            print(f"Found exactly one video: {selected_video}")
        else:
            print("Available videos in directory:")
            for idx, vid in enumerate(videos, 1):
                print(f"[{idx}] {vid}")
            
            try:
                choice = int(input(f"Select a video to split (1-{len(videos)}): "))
                if choice < 1 or choice > len(videos):
                    raise ValueError
                selected_video = videos[choice - 1]
            except (ValueError, IndexError):
                print("Invalid selection. Exiting.")
                sys.exit(1)

        try:
            parts_input = input("Enter number of parts to split (default 2): ").strip()
            num_parts = int(parts_input) if parts_input else 2
        except ValueError:
            print("Invalid input, defaulting to 2.")
            num_parts = 2

        video_full_path = os.path.join(current_dir, selected_video)
        split_video(video_full_path, num_parts)
