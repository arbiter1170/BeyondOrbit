"""
BeyondOrbit Utilities.

This module contains utility functions for vector mathematics and other common tasks.
"""

import math

def calculate_distance(point_a, point_b):
    """
    Calculates the Euclidean distance between two points in 3D space.

    Args:
        point_a (tuple): The first point (x, y, z).
        point_b (tuple): The second point (x, y, z).

    Returns:
        float: The distance between point_a and point_b.
    """
    dx = point_a[0] - point_b[0]
    dy = point_a[1] - point_b[1]
    dz = point_a[2] - point_b[2]
    return math.sqrt(dx**2 + dy**2 + dz**2)
