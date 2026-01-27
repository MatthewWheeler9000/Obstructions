from PIL import Image
import numpy as np

def processImage():
    # to change image, add it to the folder and change Image.open(<yourFileName.extension>)
    img = Image.open("ocean-wave2.jpg")
    size = (512, 256)


    resizedImg = img.resize(size).convert("L")
    # resizedImg.show()

    return np.array(resizedImg)



def printImage(imgArray):
    # iterate through array writing to a text file
    # each entry is divided by 25 and that is the number printed
    # print the whole row then enter and do it again
    with open('image.txt', 'w') as file:
        for row in imgArray:
            for col in row:
                file.write(str(col // 25))
            file.write("\n")


if __name__ == "__main__":
    # This is the "main method"
    printImage(processImage())
