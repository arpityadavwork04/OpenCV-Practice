#pylint:disable=no-member

import cv2 as cv
import numpy as np

blank = np.zeros((400,400),dtype='uint8')

rectangle = cv.rectangle(blank.copy(),(30,30),(370,370),255,-1)
circle = cv.circle(blank.copy(),(200,200),200,255,-1)

cv.imshow('Rectangle',rectangle)
cv.imshow('Circle',circle)

#bitwise And --> intersecting reg
bitwise_and=cv.bitwise_and(rectangle,circle)
cv.imshow('And',bitwise_and)

#bitwise Or --> non Intersecting reg to Intersecting reg
bitwise_or = cv.bitwise_or(rectangle,circle)
cv.imshow('Or',bitwise_or)

#bitwise XOR  --> non intersecting reg
bitwise_xor=cv.bitwise_xor(rectangle,circle)
cv.imshow('XOR',bitwise_xor)

#bitwise Not
bitwise_not = cv.bitwise_not(circle)
cv.imshow('Circle Not',bitwise_not)

cv.waitKey(0)