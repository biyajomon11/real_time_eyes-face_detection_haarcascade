import cv2
vd=cv2.VideoCapture(0)
face_cascade=cv2.CascadeClassifier('D:\\Deep learning\\Face_detection\\haarcascade_frontalface_default.xml')
eye_cascade=cv2.CascadeClassifier('D:\\Deep learning\\Face_detection\\haarcascade_eye.xml')
while True:
    sucess,frame=vd.read()
    if not sucess:
        break

    gray_image=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    cascade_img=face_cascade.detectMultiScale(gray_image)
    
    for(x,y,w,h) in cascade_img:
        cv2.rectangle(frame,pt1=(x,y),pt2=(x+w,y+h),color=(0,0,255),thickness=3)
        roi_gray = gray_image[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        cascade_img1=eye_cascade.detectMultiScale(roi_gray)
        for ex,ey,ew,eh in cascade_img1:
            cv2.rectangle(roi_color,pt1=(ex,ey),pt2=(ex+ew,ey+eh),color=(0,255,0),thickness=5) 
    cv2.imshow('video',frame)
    if cv2.waitKey(1) & 0xFF==27:   # 0xFF==27 - ASCII Code for esc key
         break
vd.release()
cv2.destroyAllWindows()
    
    



