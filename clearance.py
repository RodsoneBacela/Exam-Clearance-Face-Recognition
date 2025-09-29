import cv2
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import csv
import time
from datetime import datetime
import os


class CheckClearance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1500x900")
        self.root.title("Face Recognition")

        img = Image.open(r"images/banner.png")
        img = img.resize((1500, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        self.banner = tk.Label(self.root, image=self.photoimg)
        self.banner.pack(side="top")

        self.video_frame = tk.Frame(root)
        self.video_frame.pack(side="left")

        self.video_label = tk.Label(self.video_frame, width=800, height=770, bg="light gray")
        self.video_label.pack()

        self.details_frame = tk.Frame(root, bg="white", width=100)
        self.details_frame.pack(side="right", fill="both", expand=True)

        self.labels = {"Student Name:": tk.Label(self.details_frame, text="Student Name:", font=("Arial", 13, "bold"),
                                                 bg="white", height=2, anchor="w")}

        self.labels["Student Name:"].grid(row=0, column=0, padx=1, pady=5)
        self.student_name_value = tk.Label(self.details_frame, text="", font=("Arial", 14, "bold"), bg="white",
                                           anchor="w")
        self.student_name_value.grid(row=0, column=1, padx=10, pady=5)

        self.labels["ID:"] = tk.Label(self.details_frame, text="Student ID:", font=("Arial", 13, "bold"),
                                      bg="white", anchor="w")
        self.labels["ID:"].grid(row=1, column=0, padx=1, pady=5)
        self.student_id_value = tk.Label(self.details_frame, text="", font=("Arial", 14, "bold"), bg="white",
                                         anchor="w")
        self.student_id_value.grid(row=1, column=1, padx=10, pady=5)

        self.clearance_status_value = tk.Label(self.details_frame, text="", font=("Arial", 14, "bold"), width=10,
                                               height=2,
                                               bg="green", anchor="center", fg="white")
        self.clearance_status_value.grid(row=3, column=1, padx=10, pady=30)

        self.start_recognition_button = tk.Button(self.details_frame, text="Recognize", command=self.start_recognition,
                                                  width=12, height=1, font=("Arial", 12, "bold"), bg="black",
                                                  fg="white")
        self.start_recognition_button.grid(row=200, column=0, sticky="w", padx=10, pady=100)

        self.stop_recognition_button = tk.Button(self.details_frame, text="Stop Recognizing",
                                                 command=self.stop_recognition, width=15, height=1,
                                                 font=("Arial", 12, "bold"), bg="black", fg="white")
        self.stop_recognition_button.grid(row=200, column=1, sticky="w", padx=15, pady=100)

        self.clear_button = tk.Button(self.details_frame, text="Clear", command=self.clear_details, width=10, height=1,
                                      font=("Arial", 12, "bold"), bg="black", fg="white")
        self.clear_button.grid(row=200, column=2, sticky="w", padx=15, pady=100)

        self.faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()
        self.recognizer.read("clf.xml")

        self.video_capture = cv2.VideoCapture(0)
        self.recognizing = False

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def update_video_feed(self):
        ret, frame = self.video_capture.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = cv2.resize(frame, (600, 700))
            if self.recognizing:
                frame, person_details = self.recognize(frame)
                if person_details:
                    self.display_person_details(person_details)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            self.video_label.imgtk = imgtk
            self.video_label.config(image=imgtk)
        self.root.after(10, self.update_video_feed)

    def start_recognition(self):
        self.recognizing = True

    def stop_recognition(self):
        self.recognizing = False

    def clear_details(self):
        for value_label in [self.student_name_value, self.student_id_value, self.clearance_status_value]:
            value_label.config(text="", bg="white")

    def recognize(self, img):
        gray_img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        faces = self.faceCascade.detectMultiScale(gray_img, 1.1, 10)

        for (x, y, w, h) in faces:
            id, predict = self.recognizer.predict(gray_img[y:y + h, x:x + w])
            confidence = int((100 * (1 - predict / 300)))
            if confidence > 77:
                # Fetch person details from database based on recognized id
                person_details = self.get_person_details(id)
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 25, 255), 2)
                cv2.putText(img, f"Confidence: {confidence}%", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                            (255, 255, 255), 2)
                return img, person_details
            else:
                messagebox.showinfo("Clearance Status is not available, Please contact Business Office")
                self.stop_recognition()
        return img, None

    @staticmethod
    def get_person_details(person_id):
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='au_clearance')
        cursor = conn.cursor()
        cursor.execute(
            "SELECT student_fname, student_lname, student_id, clearance_status FROM students WHERE student_id = %s",
            (person_id,))
        person_details = cursor.fetchone()
        conn.close()
        return person_details

    def display_person_details(self, person_details):
        self.student_name_value.config(text=f"{person_details[0]} {person_details[1]}")
        self.student_id_value.config(text=f"{person_details[2]}")
        clearance_status = person_details[3]
        if clearance_status == "Cleared":
            self.clearance_status_value.config(text=clearance_status, bg="green")
            self.mark_attendance(person_details)
        else:
            self.clearance_status_value.config(text=clearance_status, bg="red")
            messagebox.showinfo("Clearance Required", "Please go to the Business Office.")
            self.stop_recognition()

    time.sleep(2)

    def mark_attendance(self, person_details):
        # Extracting relevant details
        student_name = f"{person_details[0]} {person_details[1]}"
        student_id = person_details[2]

        # Get current date and time
        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d")
        current_time = now.strftime("%H:%M:%S")

        # Create folder if it doesn't exist
        if not os.path.exists('attendance'):
            os.makedirs('attendance')

        # Check if attendance file for current date exists
        file_path = f"attendance/{current_date}.csv"
        if os.path.exists(file_path):
            # Check if student is already marked for today
            with open(file_path, mode='r', newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] == student_name and row[1] == student_id:
                        messagebox.showinfo("Attendance Marked", f"Attendance for {student_name} already marked today.")
                        self.stop_recognition()
                        return

        # Append attendance to CSV file
        with open(file_path, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([student_name, student_id, current_date, current_time])

        time.sleep(3)

        # Displaying attendance marked message
        messagebox.showinfo("Attendance Marked", f"Attendance for {student_name} marked successfully.")

        self.clear_details()
        self.stop_recognition()

    def on_closing(self):
        if messagebox.askokcancel("Quit", "Are you sure you want to quit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    obj = CheckClearance(root)
    obj.update_video_feed()
    root.mainloop()
