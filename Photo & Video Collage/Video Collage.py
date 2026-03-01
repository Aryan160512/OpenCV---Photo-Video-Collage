import cv2, numpy as np, os

imageFolder = 'Classwork\Photo & Video Collage\Images'
imageNames = []

#listdir - listing of the file names in a folder
for fileName in os.listdir(imageFolder):
    if fileName.endswith('.jpg') or fileName.endswith('.png'):
        imageNames.append(fileName)

if len(imageNames) == 0:
    print('No Image File Available')

else:
    images = []
    width, height = 1280, 426

    for imageName in imageNames:
        imagePath = os.path.join(imageFolder, imageName)
        image = cv2.imread(imagePath)
        image = cv2.resize((width, height)) 

print(imageNames)