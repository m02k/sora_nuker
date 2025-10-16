# Sora Watermark Nuker: Professional Edition (Modular)

**Project Overview**  
The Sora Watermark Nuker is a meticulously crafted, modular solution engineered to detect and eliminate watermarks from AI-generated videos, including those produced by Sora. This implementation adheres to professional software development standards, featuring a segmented codebase for enhanced modularity, GitHub compatibility, and maintainability. Optimized exclusively for CPU-based operations, it ensures accessibility across a wide range of systems. Initial release: October 16, 2025, at 07:25 AM EDT.

## Project Description

This application leverages a pre-trained YOLOv11s model (`best.pt`) for precise watermark detection and OpenCV's advanced inpainting algorithms for seamless removal. It processes videos frame-by-frame, preserving audio integrity, and supports offline functionality following initial setup. The modular architecture facilitates scalability and ease of maintenance.

## Repository Structure

- `sora_nuker/main.py`: Primary entry point and argument parsing module.
- `sora_nuker/nuker.py`: Core logic for watermark detection and removal.
- `sora_nuker/utils.py`: Utility functions for file management and validation.
- `README.md`: Comprehensive project documentation (this file).
- `.gitignore`: Excludes temporary files and caches from version control.
- `best.pt`: Pre-included YOLO model file, stored in `sora_nuker/` root.

## Installation & Usage Guide

### System Requirements
- **Operating System:** Debian 11 or later (adaptable to other Unix-like systems with minor adjustments).
- **Python:** Version 3.9 or higher (verify with `python3 --version`).
- **Internet:** Not required (pre-included `best.pt` eliminates download dependency).
- **Input File:** A video file (e.g., `real_sora.mp4`) containing the Sora watermark, placed in a designated directory.

### Software Dependencies
- **FFmpeg:** Essential for audio extraction and video merging (~50 MB).
- **Python Packages:**
  - `ultralytics`: Facilitates YOLOv11s model inference (~100 MB).
  - `opencv-python`: Enables video processing and inpainting (~60 MB).
  - `numpy`: Supports numerical computations (~20 MB).
- **Total Storage Requirement:** Approximately 230 MB for dependencies, plus 50 MB for `best.pt` (included).

### Installation Procedure
1. **Repository Cloning:**  
   ```bash
   git clone https://github.com/m02k/sora_nuker.git
   cd sora_nuker
   ```
   Confirm `best.pt` is present in the `sora_nuker/` directory (pre-included).

2. **System Dependency Installation:**  
   ```bash
   sudo apt update -y
   sudo apt install -y ffmpeg git python3-pip
   ```

3. **Python Dependency Installation:**  
   ```bash
   pip3 install ultralytics opencv-python numpy
   ```
   Ensure pip is up-to-date if issues arise: `pip3 install --upgrade pip`.  
   Validate installation: `pip3 show ultralytics opencv-python numpy`.

4. **Setup Verification:**  
   Ensure `best.pt` resides in `sora_nuker/`. If absent, manually obtain it from [https://github.com/linkedlist771/SoraWatermarkCleaner/releases/download/V0.0.1/best.pt](https://github.com/linkedlist771/SoraWatermarkCleaner/releases/download/V0.0.1/best.pt) and place it in the directory.

### Usage Instructions
Execute the application with the following command:  
```bash
python3 sora_nuker/main.py /path/to/real_sora.mp4 /path/to/remoutput.mp4
```
- **Command Arguments:**  
  - `input`: Full path to the source video file with the watermark.  
  - `output`: Full path for the output video file without the watermark.  
- **Example Usage:**  
  ```bash
  python3 sora_nuker/main.py ~/Videos/real_sora.mp4 ~/Videos/remoutput.mp4
  ```
- **Execution Details:** Progress updates are displayed (e.g., "Processing: 704x1280, 30.00 FPS, 300 frames"), concluding with a success message ("Victory!") and file size if completed.
- **Processing Time:** Approximately 5-10 minutes for a 300-frame video on a standard CPU.
- **Offline Operation:** Fully functional without internet connectivity post-installation.

### Output Verification
- Review the output video: `ffplay remoutput.mp4` or utilize a media player such as VLC.
- Confirm watermark removal in the previously marked region (e.g., bottom-right corner).

## Troubleshooting
- **Watermark Persistence:**  
  - Insert `results.show()` within the `detect_watermark` method of `nuker.py` to visualize detection. Test with a single frame (e.g., `ffmpeg -i real_sora.mp4 -frames:v 1 frame.jpg`) for debugging.  
  - Enhance detection accuracy by adjusting YOLO confidence: modify `YOLO(self.model_path, conf=0.3)`.
- **Error Handling:**  
  - "ModuleNotFoundError": Reinstall missing packages with `pip3 install`.  
  - "FileNotFoundError": Verify `best.pt` is in `sora_nuker/`.  
  - Submit detailed logs for further support.
- **Performance Optimization:**  
  CPU-based processing is standard; test with a reduced clip: `ffmpeg -i input.mp4 -frames:v 10 test.mp4`.

## Contributing
- Fork the repository to initiate contributions.
- Submit pull requests (PRs) for bug fixes, feature enhancements (e.g., GPU support), or documentation refinements.
- Log issues or suggestions via GitHub Issues.

## Acknowledgements
- Inspired by the YOLO model from [linkedlist771/SoraWatermarkCleaner](https://github.com/linkedlist771/SoraWatermarkCleaner).
- Developed using OpenCV and Ultralytics frameworks.

## Release Notes
- **October 16, 2025:** Initial public release with CPU-only optimization and pre-included `best.pt`.

---
