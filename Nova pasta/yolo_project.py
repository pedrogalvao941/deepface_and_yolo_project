from ultralytics import YOLO
import pyttsx3
import cv2

fala = pyttsx3.init()
modelo = YOLO("yolo11n.pt")
print("YOLO funcionando!")
camera = cv2.VideoCapture(0)

while True:
    sucesso, frame = camera.read()
    resultado = modelo(frame)
    mostrarresultados = resultado[0].plot()
    cv2.imshow("CAMERA", mostrarresultados)
    key = cv2.waitKey(1)

    if key == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()