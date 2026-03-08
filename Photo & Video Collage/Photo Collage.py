import cv2, numpy as np

image1 = cv2.imread('Classwork\Photo & Video Collage\Images\IMG-20230103-WA0021.jpg')
image2 = cv2.imread('Classwork\Photo & Video Collage\Images\IMG-20230103-WA0012.jpg')
image3 = cv2.imread('Classwork\Photo & Video Collage\Images\IMG-20230103-WA0019.jpg')
image4 = cv2.imread('Classwork\Photo & Video Collage\Images\IMG-20230103-WA0008.jpg')

width, height = 640, 213

image1 = cv2.resize(image1, (width, height))
image2 = cv2.resize(image2, (width, height))
image3 = cv2.resize(image3, (width, height))
image4 = cv2.resize(image4, (width, height))

#Stacking Images Horizontally
topRow = np.hstack((image1, image2))
bottomRow = np.hstack((image3, image4))

collage = np.vstack((topRow, bottomRow))

cv2.imwrite('Classwork\Photo & Video Collage\Images\Photo Collage.png', collage)

cv2.imshow('Collage', collage)
cv2.waitKey(0)
cv2.destroyAllWindows()