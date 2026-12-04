import cv2 as cv

def resacleFrame(frame, scale=0.2):
    #For Images, Video, Live Video
    width = int(frame.shape[1] * scale)  #Cols
    height = int(frame.shape[0] * scale) #Rows

    dimensions = (width,height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

def chnageRes(width,height):
    #Live Video
    capture_live.set(3,width)
    capture_live.set(4,height)

#For Image
img=cv.imread('Photos/cat.jpg')
cv.imshow('Cat',img)
resized_img=resacleFrame(img)
cv.imshow('Cat Resize',resized_img)
cv.waitKey(0)
cv.destroyAllWindows()

#For Video
capture = cv.VideoCapture('Videos/dog.mp4')
while True:
    isTrue, frame=capture.read();
    if not isTrue:
        print("Video completed or frame failed to read.")
        break


    frame_resize=resacleFrame(frame, scale=0.5)

    cv.imshow('Dog', frame)
    cv.imshow('Dog Resize', frame_resize)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()

# Live Webcam 
capture_live = cv.VideoCapture(0, cv.CAP_DSHOW)

if not capture_live.isOpened():
    print("Error: Webcam access fail hua.")
    exit()

chnageRes(640, 480) 

while True:
    isTrue, frame = capture_live.read()

    if not isTrue:
        print("Camera feed interrupt")
        break 

    cv.imshow('Live Feed', frame)

    if cv.waitKey(20) & 0xFF == ord('d'):
        break

capture_live.release()
cv.destroyAllWindows()