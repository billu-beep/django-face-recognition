import cv2

print("OpenCV version:", cv2.__version__)

print("Haar Cascade path:")
print(cv2.data.haarcascades)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Haar Cascade not loaded!")
else:
    print("Haar Cascade loaded successfully!")