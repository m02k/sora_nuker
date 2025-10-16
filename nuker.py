"""
Core watermark detection and removal logic for Sora Watermark Nuker.
"""

import cv2
import numpy as np
from ultralytics import YOLO
from .utils import verify_file

class SoraWatermarkNuker:
    """Main class to handle watermark detection and removal from video files."""

    def __init__(self):
        """Initialize the nuker with YOLO model."""
        self.model_path = "best.pt"
        if not verify_file(self.model_path):
            raise FileNotFoundError(f"❌ Model file {self.model_path} not found! Place best.pt in the sora_nuker directory.")
        self.detector = YOLO(self.model_path)

    def extract_audio(self, input_path: str, audio_path: str) -> None:
        """Extract audio from the input video."""
        subprocess.run(["ffmpeg", "-i", input_path, "-vn", "-acodec", "copy", audio_path, "-y"], check=True)

    def create_video_writer(self, width: int, height: int, fps: float) -> cv2.VideoWriter:
        """Create a VideoWriter object for output."""
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        return cv2.VideoWriter("temp_video.mp4", fourcc, fps, (width, height))

    def merge_audio_video(self, output_path: str, audio_path: str) -> None:
        """Merge processed video with original audio."""
        subprocess.run([
            "ffmpeg", "-i", "temp_video.mp4", "-i", audio_path, "-c:v", "copy", "-c:a", "aac",
            "-map", "0:v", "-map", "1:a", output_path, "-y"
        ], check=True)

    def cleanup(self, files: list) -> None:
        """Remove temporary files."""
        for f in files:
            if Path(f).exists():
                os.remove(f)

    def detect_watermark(self, frame: np.ndarray) -> np.ndarray:
        """Detect watermark using YOLO and return mask."""
        mask = np.zeros(frame.shape[:2], np.uint8)
        results = self.detector(frame, verbose=False)
        for result in results:
            for box in result.boxes:
                if box.cls == 0:  # Watermark class
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
        return mask

    def enhance_mask(self, mask: np.ndarray) -> np.ndarray:
        """Enhance mask with dilation and feathering."""
        kernel = np.ones((7, 7), np.uint8)
        mask = cv2.dilate(mask, kernel, iterations=3)
        return cv2.GaussianBlur(mask, (5, 5), 0)

    def inpaint_frame(self, frame: np.ndarray, mask: np.ndarray) -> np.ndarray:
        """Apply multi-pass inpainting to the frame."""
        if np.sum(mask) > 0:
            cleaned = cv2.inpaint(frame, mask, 5, cv2.INPAINT_NS)
            cleaned = cv2.inpaint(cleaned, mask, 7, cv2.INPAINT_TELEA)
            cleaned = cv2.inpaint(cleaned, mask, 3, cv2.INPAINT_NS)
            return cleaned
        return frame

    def process_video(self, input_path: str, output_path: str) -> None:
        """Process the entire video to remove watermarks."""
        if not Path(input_path).exists():
            print(f"❌ {input_path} not found!")
            return

        # Video properties
        cap = cv2.VideoCapture(input_path)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        print(f"📹 Processing: {width}x{height}, {fps:.2f} FPS, {total_frames} frames")
        print(f"💾 Output: {output_path}")

        # Audio and video handling
        audio_path = "temp_audio.aac"
        self.extract_audio(input_path, audio_path)
        out = self.create_video_writer(width, height, fps)

        frame_count = 0
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            mask = self.detect_watermark(frame)
            mask = self.enhance_mask(mask)
            cleaned = self.inpaint_frame(frame, mask)

            out.write(cleaned)
            frame_count += 1
            if frame_count % 30 == 0 or frame_count == total_frames:
                progress = (frame_count / total_frames) * 100
                print(f"⏳ {frame_count}/{total_frames} frames ({progress:.1f}%)")

        cap.release()
        out.release()
        self.merge_audio_video(output_path, audio_path)
        self.cleanup(["temp_video.mp4", audio_path])

        if Path(output_path).exists():
            size_mb = Path(output_path).stat().st_size / (1024 * 1024)
            print(f"✅ Victory! Clean video: {output_path} ({size_mb:.1f} MB)")
        else:
            print("❌ Output failed!")
