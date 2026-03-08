import cv2
import numpy as np
import os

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
        image = cv2.resize(image, (width, height))
        images.append(image)

    videoFile = cv2.VideoWriter('Classwork\Photo & Video Collage\Images\Video Collage.avi', cv2.VideoWriter_fourcc(*'XVID'), 1, (width, height))

    #Wrting each image as a frame on video file
    for i in images:
        videoFile.write(i)

    videoFile.release()

    for i in images:
        cv2.imshow('Video', i)
        cv2.waitKey(1000)

cv2.destroyAllWindows()