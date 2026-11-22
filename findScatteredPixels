# developed using chat gpt

import random

def scatter_pixels(pixel, radius, concentration=0.5, seed=None):
    """
    pixel: Center coordinate as (x, y).
    radius: Positive integer distance in pixels.
    concentration: Selection probability near the center, from 0 to 1.
    seed: Optional value for repeatable results.
    """
    if not isinstance(radius, int) or radius <= 0:
        raise ValueError("radius must be a positive integer")
    if not 0 <= concentration <= 1:
        raise ValueError("concentration must be between 0 and 1")

    cx, cy = pixel
    if not isinstance(cx, int) or not isinstance(cy, int):
        raise ValueError("pixel coordinates must be integers")

    rng = random.Random(seed)
    scattered = set()
    radius_squared = radius * radius

    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            distance_squared = dx * dx + dy * dy

            if distance_squared >= radius_squared:
                continue

            # Highest probability at the center; approaches zero at the edge.
            probability = concentration * (
                1 - distance_squared / radius_squared
            ) ** 2

            if rng.random() < probability:
                scattered.add((cx + dx, cy + dy))

    return scattered


# Example
pixel = (100, 100)
radius = 20

pixels = scatter_pixels(pixel, radius, concentration=0.5)

print(pixels)
print("Selected pixels:", len(pixels))
