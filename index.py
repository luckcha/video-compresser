import os
import subprocess

input_folder = r"E:\Card Data\raw reels"
output_folder = r"E:\Card Data\compressed reels"

os.makedirs(output_folder, exist_ok=True)

video_extensions = (".mp4", ".mov", ".mkv", ".avi", ".m4v", ".wmv", ".flv")

for file_name in os.listdir(input_folder):
    if file_name.lower().endswith(video_extensions):
        input_path = os.path.join(input_folder, file_name)

        name, _ = os.path.splitext(file_name)
        output_path = os.path.join(output_folder, f"{name}_compressed.mp4")

        command = [
            "ffmpeg",
            "-i", input_path,
            "-vf", "scale=-2:1080",   # keeps aspect ratio
            "-c:v", "libx265",
            "-crf", "24",             # high quality
            "-preset", "fast",        # faster processing
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "128k",
            "-y",
            output_path
        ]

        print(f"Compressing: {file_name}")
        subprocess.run(command, check=True)
        print(f"Done: {output_path}")

print("All videos compressed successfully.")
