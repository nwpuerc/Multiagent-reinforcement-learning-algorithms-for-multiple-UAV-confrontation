"""
Beauty SDK - 美颜功能SDK包
提供磨皮、美白、红润、瘦脸、大眼等功能
"""

from .beauty_filter import (
    BeautyFilter,
    create_beauty_filter,
    apply_beauty_effects
)

__version__ = "1.0.0"
__author__ = "Beauty SDK Team"
__all__ = [
    "BeautyFilter",
    "create_beauty_filter",
    "apply_beauty_effects"
]
