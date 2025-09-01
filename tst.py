import cv2

faceProto = "opencv_face_detector (1).pbtxt"
faceModel = "opencv_face_detector_uint8 (1).pb"

try:
    net = cv2.dnn.readNet(faceModel, faceProto)
    print("Model loaded successfully!")
except cv2.error as e:
    print("Error loading model:", e)
