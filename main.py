"""
Entry point for Sora Watermark Nuker.
"""

import argparse
from .nuker import SoraWatermarkNuker

def main():
    """Parse arguments and run the watermark nuker."""
    parser = argparse.ArgumentParser(description="Sora Watermark Nuker (CPU-Only)")
    parser.add_argument("input", help="Input video file path")
    parser.add_argument("output", help="Output video file path")
    args = parser.parse_args()

    nuker = SoraWatermarkNuker()
    nuker.process_video(args.input, args.output)

if __name__ == "__main__":
    main()
