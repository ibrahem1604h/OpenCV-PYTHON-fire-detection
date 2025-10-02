import cv2
import pygame
import time

file = cv2.CascadeClassifier("fire_detection_cascade_model.xml")
cap = cv2.VideoCapture(0)

while True:
    rat, Frame = cap.read()
    gray = cv2.cvtColor(Frame, cv2.COLOR_BGR2GRAY)
    fil = file.detectMultiScale(Frame, 1.2, 5)
    for (x, y, w, h) in fil:
        fir_gry = gray[y:y+h, x:x+w]
        fir_color = Frame[y:y+h, x:x+w]
        print("fireeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
        # تهيئة الصوت
        if True:
            pygame.mixer.init()

# تحميل     الملف الصوتي (MP3 أو WAV)
            pygame.mixer.music.load("mixkit-security-facility-breach-alarm-994.wav")

# تشغيل     الصوت
            pygame.mixer.music.play()
        
    cv2.imshow("ibrahim", Frame)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
