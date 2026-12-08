
def calculate_brightness(img):
    if len(img) == 0:
        return -1

    mysum = 0
    tmp = len(img[0])
    for i in range(1,len(img)):
        if len(img[i]) != tmp:
            return -1

    for i in range(len(img)):
        for j in range(len(img[0])):
            if img[i][j] < 0 or img[i][j] > 255:
                return -1
            mysum += img[i][j]
    return mysum / (len(img) * len(img[0]))