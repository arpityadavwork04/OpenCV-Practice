# pylint:disable=no-member

import cv2 as cv

# 1. Load the Haar Cascade classifier
cascade_path = 'Face_INFO/haarcascade_face_dec.xml'
haar_cascade = cv.CascadeClassifier(cascade_path)

if haar_cascade.empty():
  # Fallback to OpenCV's built-in cascade if your local XML file is missing
  cascade_path = cv.data.haarcascades + 'haarcascade_frontalface_default.xml'
  haar_cascade = cv.CascadeClassifier(cascade_path)
  if haar_cascade.empty():
    raise FileNotFoundError('Failed to load Haar Cascade XML classifier.')

# 2. Initialize the webcam (Index 0 is usually the built-in laptop camera)
capture = cv.VideoCapture(0)

if not capture.isOpened():
  raise RuntimeError(
      'Could not access the webcam. Check app permissions or camera index.'
  )

print("Webcam initialized. Press 'q' to exit.")

# 3. Process video stream frame-by-frame
while True:
  is_success, frame = capture.read()
  if not is_success:
    print('Failed to grab frame from camera.')
    break

  # Preprocess: convert to grayscale for faster detection processing
  gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

  # Detect faces in real-time
  # scaleFactor=1.1, minNeighbors=5 balances accuracy and false-positive suppression
  faces_rect = haar_cascade.detectMultiScale(
      gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
  )

  # Draw bounding boxes around detected faces
  for x, y, w, h in faces_rect:
    cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), thickness=2)

  # Display face count overlay on video frame
  cv.putText(
      frame,
      f'Faces Detected: {len(faces_rect)}',
      (20, 40),
      cv.FONT_HERSHEY_SIMPLEX,
      0.8,
      (0, 255, 0),
      2,
  )

  # Display the live frame
  cv.imshow('Live Face Detection', frame)

  # Break loop when 'q' key is pressed (Wait 1ms between frames)
  if cv.waitKey(1) & 0xFF == ord('q'):
    break

# 4. Release camera resource and destroy GUI windows
capture.release()
cv.destroyAllWindows()