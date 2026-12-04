#pylint:disable=no-member

import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img=cv.imread('Photos/cats.jpg')
cv.imshow('Cats',img)

blank=np.zeros(img.shape[:2],dtype='uint8')

mask=cv.circle(blank.copy(),(img.shape[1]//2,img.shape[0]//2),100,255,-1)

masked=cv.bitwise_and(img,img,mask=mask)
cv.imshow('Masked',masked)

plt.figure()
plt.title('Colour Hist')
plt.xlabel('Bins')
plt.ylabel('No of Bins')
plt.xlim([0,256])
colors = ('b' , 'g' , 'r')
for i,col in enumerate(colors):
    hist=cv.calcHist(images=[img], channels=[i], mask=mask, histSize=[256], ranges=[0, 256])
    plt.plot(hist, color=col )

plt.show()

cv.waitKey(0)