#pylint:disable=no-member

import cv2 as cv

img = cv.imread('Photos/group 1.jpg')
cv.imshow('Group',img)

gray=cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('GRAY',gray)

haar_cascade=cv.CascadeClassifier('Face_INFO/haarcascade_face_dec.xml')

faces_rect=haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

print('Number Of faces',len(faces_rect))

for( x,y,w,h) in faces_rect:
    cv.rectangle(img, (x,y),(x+w,y+h), (0,255,0),thickness=2)

cv.imshow('Detected Face',img)

cv.waitKey(0)