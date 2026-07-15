import yt_dlp
import cv2
import os

def download_and_extract(url, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Download video
    print(f"Downloading best video from {url}...")
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]/bestvideo',
        'outtmpl': os.path.join(output_dir, 'temp_video.%(ext)s'),
        'quiet': False
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_path = ydl.prepare_filename(info)
        
    print(f"Video downloaded to {video_path}")
    
    # 2. Extract frames
    print("Extracting frames...")
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Error: Could not open video.")
        return
        
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"Total frames in video: {total_frames}")
    
    # We want 24 frames
    num_frames_to_extract = 24
    interval = total_frames // num_frames_to_extract
    
    for i in range(num_frames_to_extract):
        frame_number = i * interval
        # Set frame position
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()
        
        if ret:
            # OpenCV uses BGR, we want to save it directly, cv2.imwrite handles it
            out_file = os.path.join(output_dir, f"{i:02d}.png")
            cv2.imwrite(out_file, frame)
            print(f"Saved {out_file} (from frame {frame_number})")
        else:
            print(f"Error reading frame {frame_number}")
            
    cap.release()
    print("Frame extraction complete.")
    
    # 3. Cleanup
    try:
        os.remove(video_path)
        print(f"Deleted temporary video {video_path}")
    except OSError as e:
        print(f"Error deleting temporary video: {e}")

if __name__ == "__main__":
    youtube_url = "https://www.youtube.com/watch?v=CSfri4U9w28"
    assets_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "youtube_timelapse")
    
    download_and_extract(youtube_url, assets_dir)
