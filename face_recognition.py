from tkinter import *
from PIL import Image, ImageTk
import os
import mysql.connector
import cv2
import numpy as np
from tkinter import messagebox

class FaceRecognition:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition Panel")

        # first header image
        img = Image.open(r"images/banner.png")
        img = img.resize((1366, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        # background image
        bg1 = Image.open(r"images/main.png")
        bg1 = bg1.resize((1366, 768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)

        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=768)

        # title section
        title_lb1 = Label(bg_img,
                          text="Instructions: Make sure to train the dataset before checking clearance status",
                          font=("verdana", 12, "bold"), fg="red", bg="white")
        title_lb1.place(x=0, y=0, width=1360, height=60)

        # Train dataset button
        train_img = Image.open(r"images/train.png")
        train_img = train_img.resize((250, 190), Image.Resampling.LANCZOS)
        self.train_img_photo = ImageTk.PhotoImage(train_img)

        train_btn = Button(bg_img, command=self.train_classifier, image=self.train_img_photo, cursor="hand2")
        train_btn.place(x=450, y=170, width=250, height=190)

        train_btn_text = Button(bg_img, command=self.train_classifier, text="Train Dataset", cursor="hand2",
                                font=("tahoma", 15, "bold"), bg="white", fg="black")
        train_btn_text.place(x=450, y=350, width=250, height=45)

        # Face detection button
        detect_img = Image.open(r"images/scan.png")
        detect_img = detect_img.resize((250, 190), Image.Resampling.LANCZOS)
        self.detect_img_photo = ImageTk.PhotoImage(detect_img)

        detect_btn = Button(bg_img, command=self.face_recog, image=self.detect_img_photo, cursor="hand2")
        detect_btn.place(x=750, y=170, width=250, height=190)

        detect_btn_text = Button(bg_img, command=self.face_recog, text="Face Detector", cursor="hand2",
                                 font=("tahoma", 15, "bold"), bg="white", fg="black")
        detect_btn_text.place(x=750, y=350, width=250, height=45)

    def train_classifier(self):
        data_dir = "data_img/"
        faces = []
        ids = []

        for file_name in os.listdir(data_dir):
            if file_name.endswith('.jpg'):
                try:
                    id_str = file_name.split('_')[0]
                    id = int(id_str)
                    img_path = os.path.join(data_dir, file_name)
                    img = Image.open(img_path).convert('L')
                    img_np = np.array(img, 'uint8')
                    faces.append(img_np)
                    ids.append(id)
                except ValueError:
                    print("Warning: invalid ID in filename:", file_name)

        if not faces:
            messagebox.showerror("Error", "No images found to train!", parent=self.root)
            return

        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("clf.xml")

        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training Dataset Completed!", parent=self.root)


    def draw_boundary(self, img, classifier, scaleFactor, minNeighbors, clf):
        gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        features = classifier.detectMultiScale(gray_img, scaleFactor, minNeighbors)

        for (x, y, w, h) in features:
            id, predict = clf.predict(gray_img[y:y + h, x:x + w])
            confidence = int((100 * (1 - predict / 300)))

            if confidence > 77:
                conn = mysql.connector.connect(user='root', password='', host='localhost', database='au_clearance')
                cursor = conn.cursor()
                cursor.execute("SELECT student_fname, student_id, clearance_status FROM students WHERE student_id=%s", (id,))
                student_data = cursor.fetchone()
                if student_data:
                    student_fname, student_id, clearance_status = student_data
                    cv2.putText(img, f"Name: {student_fname}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 0), 2)
                    cv2.putText(img, f"ID: {student_id}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 0), 2)
                    cv2.putText(img, f"Confidence: {confidence}%", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 0), 2)
                conn.close()
        return img

    # ================== Recognize Faces =====================
    def recognize(self, img, clf, facecascade):
        return self.draw_boundary(img, facecascade, 1.1, 10, clf)

    def face_recog(self):
        facecascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("clf.xml")

        cap = cv2.VideoCapture(0)
        while True:
            ret, img = cap.read()
            if not ret:
                break
            img = self.recognize(img, recognizer, facecascade)
            cv2.imshow("Face Detector", img)

            if cv2.waitKey(1) & 0xFF == 13:  # Press Enter to exit
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = FaceRecognition(root)
    root.mainloop()
