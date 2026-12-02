import cv2
import numpy as np

def aplicar_ROI(imagen):
    altura, ancho = imagen.shape[:2]
    cuadrado_interes = np.array([[(int(ancho * 0.5), int(altura * 0.55)), (int(ancho * 0.72), int(altura * 0.55)), (int(ancho * 0.90), int(altura*0.75)), (int(ancho * 0.45), int(altura*0.75)),]], dtype=np.int32)

    mascara = np.zeros_like(imagen)

    cv2.fillPoly(mascara, cuadrado_interes, 255)

    imagen_roi = cv2.bitwise_and(imagen, mascara)

    return imagen_roi

cap = cv2.VideoCapture("PracticaAutopilot.mp4")

while(1):
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    edges_recortados = aplicar_ROI(edges)


    lines = cv2.HoughLinesP(edges_recortados, 1, np.pi/180, 50, minLineLength=100, maxLineGap=20)

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0] if len(line.shape) > 1 else line
            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

    cv2.imshow('Original', frame)
    cv2.imshow('Edges', edges_recortados)

    k = cv2.waitKey(25) & 0xFF
    if k == 27:
        break

cap.release()
cv2.destroyAllWindows()

