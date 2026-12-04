import cv2 as cv

# img1=cv.imread('Photos/cat.jpg')
# img2=cv.imread('Photos/cat_large.jpg') 
# """ Image ka frame Bhaut badha h so bahr chale jata h """

# cv.imshow('Cat',img1)
# cv.imshow('Cat_Large',img2)

# cv.waitKey(0)

capture = cv.VideoCapture('Videos/dog.mp4')

""" cv.waitKey(20): 20 millisecond ruko aur dekho keyboard par kya press hua.
    & 0xFF: Us pressed key ke code ko clean 8-bit integer me convert karo.
    == ord('d'): Check karo kya ye cleaned code 'd' ke code (100) ke barabar hai? 
"""

while True:
    isTrue, frame=capture.read()
    cv.imshow('Video', frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

""" Since After Last frame it will than also find next frame but it don't get it """
""" (-215:Assertion failed) means image/frame not find """

capture.release()
cv.destroyAllWindows()
