#pylint:disable=no-member

import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('Photos/cats.jpg')
cv.imshow('Cats',img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray',gray)

#GrayScale Histogram
gray_hist=cv.calcHist([gray], [0], None , [256], [0,256])

plt.figure()
plt.title('GRAY SCALE HISTOGRAM')
plt.xlabel('Bins')
plt.ylabel('No Of  Pixels')
plt.plot(gray_hist)
plt.xlim([0,256])
plt.show()