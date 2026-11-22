from PIL import Image, ImageDraw
from drawCurve import findCurvePixels

# w = width of image in pixels
# h = height of image in pixels
def calcFib(w, h):
    currWidth = 2
    currHeight = 1
    fibValues = [0, 1, 1]

    # calculate fibonacci sequence values that will fit within
    # the width and height values provided
    while (currWidth <= w or currHeight <= h): # changing or to and makes sure the center is always inside the range of the page, but it cannot handle long images
        fn = fibValues[-1] + fibValues[-2]
        fibValues.append(fn)
        if (currWidth == fn):
            currHeight += fn
        else:
            if (currHeight == fn):
                currWidth += fn

    # removing this code segment allows the spiral to continue to the edge of the page
    # remove overflowing pixel size values from calcFib result
    # if (len(fibValues) > 0):
    #     if (currWidth > currHeight and currWidth > w):
    #         currWidth = currWidth - fibValues[-1]
    #     else:
    #         if (currHeight > currWidth and currHeight > h):
    #             currHeight = currHeight - fibValues[-1]
    #     fibValues.pop(-1)

    # else:
    #     raise ValueError("error 201: fatal error occured - index by -1 failed")

    return fibValues, currWidth, currHeight

def calcPixels(w, h):
    # 0 = right, 1 = top, 2 = left, 3 = bottom
    toggle = 0 

    # calculate fibonacci and remove first numbers
    fib, centerOrigin = calcCenter(w, h)
    fib.pop(0)
    fib.pop(0)
    
    # set starting pixel
    # pixels will have [center x, center y, radius, toggle]
    pixelList = []
    center = [centerOrigin[0], centerOrigin[1], 0, 0]
    pixelList.append(center)

    
    for i in range(len(fib)):
        if (i - 1 == -1):
            prevBoxInc = 1
        else:
            prevBoxInc = fib[i-1]
        boxInc = fib[i]
        lastPixelX = pixelList[-1][0]
        lastPixelY = pixelList[-1][1]

        # increase right
        if (toggle == 0):
            # newPixel = [(lastPixelX + boxInc), (lastPixelY + boxInc - 1), boxInc - 1, toggle]
            newPixel = [(lastPixelX + 1), (lastPixelY - (boxInc - prevBoxInc)), boxInc - 1, toggle]
            toggle += 1

        # increase top
        elif (toggle == 1):
            newPixel = [(lastPixelX - (boxInc - prevBoxInc)), (lastPixelY - 1), boxInc - 1, toggle]
            toggle += 1

        # increase left
        elif (toggle == 2):
            newPixel = [(lastPixelX - 1), (lastPixelY + (boxInc - prevBoxInc)), boxInc - 1, toggle]
            toggle += 1

        # increase bottom
        elif (toggle == 3):
            newPixel = [(lastPixelX + (boxInc - prevBoxInc)), (lastPixelY + 1), boxInc - 1, toggle]
            toggle = 0

        else:
            raise ValueError("error 101: fatal error encountered.")

        pixelList.append(newPixel)

    return(pixelList)

def calcCenter(w, h):
    # calculate size values for fibonacci
    fib, maxWidth, maxHeight = calcFib(w, h)

    # calcualte center based off fibonacci sizing
    centerX = 0
    centerY = 0
    center = [0, 0]
    toggle = 0 # 0 = right, 1 = top, 2 = left, 3 = bottom

    for i in range(2, len(fib)):
        value = fib[i]

        # increase right
        if (toggle == 0):
            toggle += 1

        # increase top (changes orgin location)
        elif (toggle == 1):
            centerY += value
            toggle += 1

        # increase left (changes orgin location)
        elif (toggle == 2):
            centerX += value
            toggle += 1

        # increase bottom
        elif (toggle == 3):
            toggle = 0

        else:
            raise ValueError("error 102: fatal error encountered.")
        
    center[0] = centerX
    center[1] = centerY

    return fib, center

def findFullPixels(w, h):
    points = set()
    for value in calcPixels(w, h):
        pixels = findCurvePixels(value[0], value[1], value[2], value[3])
        points.update(pixels)

    return set(points)

if __name__== "__main__":
    width = 4096
    height = 2048

    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)

    pixels = findFullPixels(width, height)
    print(pixels)


    for point in pixels:
        draw.point(point, fill="black")

    image.show()
