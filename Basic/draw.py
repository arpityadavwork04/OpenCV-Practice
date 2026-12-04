import cv2 as cv
import numpy as np

blank=np.zeros((500,500,3),dtype='uint8')
#500x500 and conatain RGB -> 3
#cv.imshow('Blank',blank)

#paint the image a certain colour
blank[200:300, 300:400]= 0,0,225
#cv.imshow('Green',blank)

#draw rectangle
cv.rectangle(blank,(0,0),(200,300),(0,255,0),thickness=-1)
#cv.imshow('Rectangle',blank)

#draw circle
cv.circle(blank,(blank.shape[1]//2,blank.shape[0]//2),40,(0,0,255),thickness=-1)
#cv.imshow('Circle',blank)

#draw line
cv.line(blank,(0,0),(500,500),(255,255,255),thickness=3)
#cv.imshow('Line',blank)

#write text
cv.putText(blank,'Arpit',(210,150),cv.FONT_HERSHEY_COMPLEX,4.0,(255,255,255))
cv.imshow('Text',blank)

cv.waitKey(0)
cv.destroyAllWindows