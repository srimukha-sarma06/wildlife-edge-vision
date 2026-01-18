from picamera2 import Picamera2
import cv2 as cv
from ultralytics import YOLO

picam = Picamera2()
config = picam.create_preview_configuration(
    main={"format": "RGB888", "size": (640, 640)} #Set to YOLOv8n's default image size until the resolution is decided
)
picam.configure(config)
picam.start()

model = YOLO(r"C:\Users\Srimu\OneDrive\Desktop\RIGAI\Combined_Best.pt")

while True:
    frame = picam.capture_array()

    results = model.predict(frame, conf=0.4, verbose=False)

    annotated_frame = results[0].plot()

    annotated_frame = cv.cvtColor(annotated_frame, cv.COLOR_BGR2RGB)

    cv.imshow('Result', annotated_frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

picam.stop()
cv.destroyAllWindows()
