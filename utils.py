"""
Utility functions for Sora Watermark Nuker.
"""

from pathlib import Path

def verify_file(path: str) -> bool:
    """Verify if a file exists."""
    return Path(path).exists()
