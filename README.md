Video Compression Script (FFmpeg + Python)
Overview
This Python script compresses videos from an input folder and saves optimized versions in an output folder using FFmpeg (H.265 codec). It reduces file size while maintaining high quality.
Requirements
1. Python 3.7 or above
2. FFmpeg installed and added to system PATH
Folder Setup
Update paths in script:
input_folder = E:\Card Data\raw reels
output_folder = E:\Card Data\compressed reels
Supported Formats
.mp4, .mov, .mkv, .avi, .m4v, .wmv, .flv
How It Works
Reads each video → compresses via FFmpeg → saves as originalname_compressed.mp4
Compression Settings
scale=-2:1080 → Resize to 1080p while keeping aspect ratio
libx265 → Efficient compression codec
crf=24 → Balanced quality and size
preset=fast → Faster processing
aac 128k → Audio compression
Run Script
python compress_videos.py
Output
Compressed files saved in: E:\Card Data\compressed reels
Notes
- Existing files will be overwritten
- Ensure enough disk space
- Processing time depends on system performance
