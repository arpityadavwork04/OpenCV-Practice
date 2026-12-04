import cv2 as cv
import numpy as np

img = cv.imread('Photos/group 1.jpg')

cv.imshow('Group', img)

#Translation
def translate(img, x, y):
    transMat = np.float32([[1, 0, x], [0, 1, y]])
    dimension = (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimension)

#x--> right
#y--> down
#-x--> left
#-y--> up

trans_img = translate(img,100,100)
cv.imshow('translated',trans_img)

#Roatation
def rotate(img, angle, roPoint=None):
    (height,width)=img.shape[:2]

    if roPoint is None:
        roPoint=(width//2,height//2)

    roPoint=cv.getRotationMatrix2D(roPoint,angle,1.0)
    dimension=(width,height)

    return cv.warpAffine(img,roPoint,dimension)

rotated=rotate(img,45)
#for roatate image of roatate wo have to add two function
cv.imshow('Roatated',rotated)

#resizeing
resized=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow("resized",resized)

#Fliping
flip=cv.flip(img, 1)
cv.imshow('Flip',flip)

#croping
cropped=img[200:400 , 300:400]
cv.imshow('Cropped',cropped)