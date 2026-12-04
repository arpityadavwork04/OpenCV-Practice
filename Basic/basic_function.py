import cv2 as cv
import numpy as np

# 1. Read in an image
img = cv.imread('Photos/park.jpg')

if img is None:
    print("Error: Image path invalid or file missing.")
    exit()

cv.imshow('1. Original Park', img)

# 2. Converting to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('2. Gray', gray)

# 3. Blur (Using gray image is better for edge pipeline)
blur = cv.GaussianBlur(gray, (7,7), cv.BORDER_DEFAULT)
cv.imshow('3. Blur', blur)

# 4. Edge Cascadecanny = cv.Canny(blur, 125, 175)\
cv.imshow('4. Canny Edges', canny) #type:ignore

# 5. Dilating the image (Correct Numpy kernel usage)
kernel = np.ones((3,3), np.uint8)  # 7x7 high iterations image blowup kar deta hai, 3x3 is standard
dilated = cv.dilate(canny, kernel, iterations=3) #type:ignore
cv.imshow('5. Dilated', dilated)

# 6. Eroding
eroded = cv.erode(dilated, kernel, iterations=3)
cv.imshow('6. Eroded', eroded)

# 7. Resize
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow('7. Resized', resized)

# 8. Cropping (img[Y_start:Y_end, X_start:X_end])
cropped = img[50:200, 200:400]
cv.imshow('8. Cropped', cropped)

# Essential: Keep windows active
cv.waitKey(0)
cv.destroyAllWindows()