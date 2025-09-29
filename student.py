import os
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

import cv2
import mysql.connector
from PIL import Image, ImageTk


class RegisterStudent:
    def __init__(self, root):
        self.root = root
        self.root.geometry("720x768")
        self.root.title("Register Student")

        # -----------Variables-------------------
        self.var_std_name = StringVar()
        self.var_std_lname = StringVar()
        self.var_std_id = StringVar()
        self.var_college = StringVar()
        self.var_program = StringVar()
        self.var_clearance = StringVar()
        self.var_radio1 = StringVar()

        # ---------------- Header Image ----------------
        img = Image.open(r"images/banner.png")
        img = img.resize((1366, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        # ---------------- Background Image ----------------
        bg1 = Image.open(r"images/main.png")
        bg1 = bg1.resize((1366, 768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)
        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=720, height=800)

        # ---------------- Main Frame ----------------
        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=10, y=55, width=690, height=510)

        form_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details",
                                font=("verdana", 12, "bold"), fg="red")
        form_frame.place(x=10, y=10, width=660, height=480)

        # ---------------- Form Fields ----------------
        Label(form_frame, text="Student Name: ", font=("verdana", 12, "bold"), fg="black", bg="white").grid(row=0, column=0, padx=5, pady=1, sticky=W)
        ttk.Entry(form_frame, textvariable=self.var_std_name, width=15, font=("verdana", 12, "bold")).grid(row=1, column=0, padx=5, pady=1, sticky=W)

        Label(form_frame, text="Student Surname: ", font=("verdana", 12, "bold"), fg="black", bg="white").grid(row=0, column=2, padx=5, pady=1, sticky=W)
        ttk.Entry(form_frame, textvariable=self.var_std_lname, width=15, font=("verdana", 12, "bold")).grid(row=1, column=2, padx=5, pady=1, sticky=W)

        Label(form_frame, text="Student ID: ", font=("verdana", 12, "bold"), fg="black", bg="white").grid(row=2, column=0, padx=5, pady=1, sticky=W)
        ttk.Entry(form_frame, textvariable=self.var_std_id, width=15, font=("verdana", 12, "bold")).grid(row=3, column=0, padx=5, pady=1, sticky=W)

        # ---------------- College / Program ----------------
        def populate_college(event):
            selected_college = self.var_college.get()
            programs = {
                "CBPLG": ("Select Program", "Accounting", "Business Management", "Public Administration", "Economics", "Marketing"),
                "CEAS": ("Select Program", "Computer Science", "Computer Information System", "Software Engineering", "Artificial Intelligence"),
                "CHANS": ("Select Program", "Health Services", "Medical Laboratory", "Agribusiness", "Agriculture"),
                "CSSTH": ("Select Program", "Education", "International Relation", "Theology", "Divinity", "Social Work", "Psychology", "Journalism"),
                "SCHOOL OF LAW": ("Select Program", "law Honours")
            }.get(selected_college, ("Select Program",))
            self.var_program.set(programs[0])
            program_combo["values"] = programs

        Label(form_frame, text="College", font=("verdana", 12, "bold"), bg="white", fg="black").grid(row=2, column=2, padx=5, pady=10, sticky=W)
        college_combo = ttk.Combobox(form_frame, textvariable=self.var_college, width=15, font=("verdana", 12, "bold"), state="readonly")
        college_combo["values"] = ("Select College", "CBPLG", "CEAS", "CHANS", "CSSTH", "SCHOOL OF LAW")
        college_combo.current(0)
        college_combo.grid(row=3, column=2, padx=5, pady=1, sticky=W)
        college_combo.bind("<<ComboboxSelected>>", populate_college)

        Label(form_frame, text="Program", font=("verdana", 12, "bold"), bg="white", fg="black").grid(row=4, column=0, padx=5, pady=10, sticky=W)
        program_combo = ttk.Combobox(form_frame, textvariable=self.var_program, width=15, font=("verdana", 12, "bold"), state="readonly")
        program_combo.grid(row=5, column=0, padx=5, pady=1, sticky=W)

        Label(form_frame, text="Clearance Status", font=("verdana", 12, "bold"), bg="white", fg="black").grid(row=4, column=2, padx=5, pady=10, sticky=W)
        clearance_combo = ttk.Combobox(form_frame, textvariable=self.var_clearance, width=15, font=("verdana", 12, "bold"), state="readonly")
        clearance_combo["values"] = ("Cleared", "Not Cleared")
        clearance_combo.current(0)
        clearance_combo.grid(row=5, column=2, padx=5, pady=10, sticky=W)

        # ---------------- Radio Buttons ----------------
        ttk.Radiobutton(form_frame, text="Take Photo Sample", variable=self.var_radio1, value="Yes").grid(row=9, column=0, padx=5, pady=30, sticky=W)
        ttk.Radiobutton(form_frame, text="No Photo Sample", variable=self.var_radio1, value="No").grid(row=9, column=1, padx=5, pady=30, sticky=W)

        # ---------------- Button Frame ----------------
        btn_frame = Frame(form_frame, bd=2, bg="white", relief=RIDGE, borderwidth=0)
        btn_frame.place(x=10, y=390, width=635, height=60)

        Button(btn_frame, command=self.add_data, text="Save", width=7, font=("verdana", 12, "bold"), fg="white", bg="green", borderwidth=0).grid(row=0, column=0, padx=5, pady=10, sticky=W)
        Button(btn_frame, command=self.reset_data, text="Reset", width=7, font=("verdana", 12, "bold"), fg="white", bg="black", borderwidth=0).grid(row=0, column=3, padx=5, pady=10, sticky=W)
        Button(btn_frame, command=self.generate_dataset, text="Take Pic", width=9, font=("verdana", 12, "bold"), fg="white", bg="black", borderwidth=0).grid(row=0, column=4, padx=5, pady=10, sticky=W)

    # ---------------- Functions ----------------
    def add_data(self):
        if (self.var_std_name.get() == "" or self.var_std_lname.get() == "" or
                self.var_std_id.get() == "" or self.var_college.get() == "Select College" or
                self.var_program.get() == "Select Program" or self.var_clearance.get() == "" or
                self.var_radio1.get() == ""):
            messagebox.showerror("Error", "Please Fill All Fields!", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='au_clearance')
            mycursor = conn.cursor()
            mycursor.execute(
                "INSERT INTO students (student_id, student_fname, student_lname, college, program, clearance_status, photo_sample) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s)",
                (self.var_std_id.get(), self.var_std_name.get(), self.var_std_lname.get(),
                 self.var_college.get(), self.var_program.get(), self.var_clearance.get(), self.var_radio1.get())
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "All Records are Saved!", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def reset_data(self):
        self.var_std_name.set("")
        self.var_std_lname.set("")
        self.var_std_id.set("")
        self.var_college.set("Select College")
        self.var_program.set("Select Program")
        self.var_clearance.set("Cleared")
        self.var_radio1.set("")

    def generate_dataset(self):
        if (self.var_std_id.get() == "" or self.var_std_name.get() == "" or self.var_std_lname.get() == "" or
                self.var_college.get() == "Select College" or self.var_program.get() == "Select Program" or
                self.var_clearance.get() == ""):
            messagebox.showerror("Error", "Please Fill All Fields!", parent=self.root)
            return

        try:
            face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            def face_croped(img):
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                for (x, y, w, h) in faces:
                    return img[y:y + h, x:x + w]
                return None

            cap = cv2.VideoCapture(0)
            student_id = self.var_std_id.get()
            img_id = 0

            student_dir = "data_img"
            if not os.path.exists(student_dir):
                os.makedirs(student_dir)

            while True:
                ret, my_frame = cap.read()
                if face_croped(my_frame) is not None:
                    img_id += 1
                    face = cv2.resize(face_croped(my_frame), (500, 500))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                    file_path = os.path.join(student_dir, f"{student_id}_{img_id}.jpg")
                    cv2.imwrite(file_path, face)
                    cv2.putText(face, str(img_id), (300, 300), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                    cv2.imshow("Capture Images", face)

                if cv2.waitKey(1) == 13 or img_id >= 100:
                    break

            cap.release()
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", "Generating dataset completed!", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = RegisterStudent(root)
    root.mainloop()
