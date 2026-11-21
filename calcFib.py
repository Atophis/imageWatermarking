# w = width of image in pixels
# h = height of image in pixels
def calcFib(w, h):
    currWidth = 2
    currHeight = 1
    fibValues = [0, 1, 1]

    while (currWidth < w and currHeight < h):
        fn = fibValues[-1] + fibValues[-2]
        fibValues.append(fn)
        if (currWidth == fn):
            currHeight += fn
        else:
            if (currHeight == fn):
                currWidth += fn
    
    return fibValues

def calcPixels(w, h):
    toggle = 0

    # set starting pixel
    pixelList = []
    center = [int(w/2), int(h/2)]
    pixelList.append(center)

    # calculate fibonacci and remove first numbers
    fib = calcFib(w, h)
    fib.pop(0)
    fib.pop(0)

    for boxInc in fib:
        lastPixelX = pixelList[-1][0]
        lastPixelY = pixelList[-1][1]

        # increase right
        if (toggle == 0):
            toggle += 1
            newPixel = [(lastPixelX + boxInc), (lastPixelY + boxInc - 1)]

        # increase top
        elif (toggle == 1):
            toggle += 1
            newPixel = [(lastPixelX - boxInc + 1), (lastPixelY + boxInc)]

        # increase left
        elif (toggle == 2):
            toggle += 1
            newPixel = [(lastPixelX - boxInc), (lastPixelY - boxInc + 1)]

        # increase bottom
        elif (toggle == 3):
            toggle = 0
            newPixel = [(lastPixelX + boxInc - 1), (lastPixelY - boxInc)]

        else:
            print("fatal error encountered.")
            return None

        pixelList.append(newPixel)

    return(pixelList)


if __name__== "__main__":
    width = 401
    height = 401

    # note that the edge has to start at 0, not 1 for the center calculation to work
    print(calcPixels(width, height))
