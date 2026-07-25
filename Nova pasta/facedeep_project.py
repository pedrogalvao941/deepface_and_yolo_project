#caso não seja localizado o deepface, baixe a versão 3.10 do Python
#e aperte ctrl + shift + p e selecione: python select interpreter
#e selecione a versão 3.10
#lembre-se de instalar todas as bibliotecas que foram importadas neste projeto
#espere por um tempo, deepface tende a demorar para encontrar seu rosto
#para parar a aplicação, aperte no botão de parar a aplicação ou feche o Visual Studio Code
import pyttsx3
import cv2
from deepface import DeepFace
import time
fala = pyttsx3.init()

print("DeepFace funcionando!")

camera = cv2.VideoCapture(0)

while True:
 try:
  sucesso, frame = camera.read()
  
  resultadinho = DeepFace.find(
                  img_path=frame,
                  db_path="rostos",
                  detector_backend="retinaface"
              )
  if len(resultadinho[0]) > 0:
        fala.say("PEDRO DETECTADO")
        fala.runAndWait()
 except:
  pass
 key = cv2.waitKey(1)
 if key == ord("q"):
        break