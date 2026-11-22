# developed using chat gpt
# note: if radius is 0, it will draw a pixel at the center location
# to draw a proper curve for one fibonacci box, do the size - 1

# change based on toggle
def addPoint(dx, dy, toggle):
    if toggle == 1:
        px, py = dx, -dy

    elif toggle == 2:
        px, py = -dy, -dx

    elif toggle == 3:
        px, py = -dx, dy

    else:
        px, py = dy, dx

    return px, py

# find pixels in curve
def findCurvePixels(cx, cy, radius, toggle):
    if not isinstance(radius, int) or radius < 0:
        raise ValueError("radius must be a nonnegative integer")

    # points = set()
    points = []
    x, y = radius, 0
    error = 1 - radius

    while (x >= y):
        px, py = addPoint(x, y, toggle)
        points.append((cx + px, cy + py))

        px, py = addPoint(y, x, toggle)
        points.append((cx + px, cy + py))

        y += 1
        if (error < 0):
            error += 2 * y + 1
        else:
            x -= 1
            error += 2 * (y - x) + 1

    # return sorted(points)
    return points
