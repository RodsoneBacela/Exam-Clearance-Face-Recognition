from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from student import RegisterStudent
from face_recognition import FaceRecognition
from manage import ManageStudent
import os


class FaceRecognitionSystem:
    def __init__(self, root):
        self.new_window = None
        self.app = None
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face_Recognition_System")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # ------------------ Header Image ------------------
        img = Image.open(r"images/banner.png")
        img = img.resize((1366, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        # ------------------ Background Image ------------------
        bg1 = Image.open(r"images/main.png")
        bg1 = bg1.resize((1366, 768), Image.Resampling.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)

        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=768)

        # ------------------ Student Button ------------------
        std_img_btn = Image.open(r"images/reg.png")
        std_img_btn = std_img_btn.resize((250, 190), Image.Resampling.LANCZOS)
        self.std_img1 = ImageTk.PhotoImage(std_img_btn)

        std_b1 = Button(bg_img, command=self.student_pannels, image=self.std_img1, cursor="hand2", borderwidth=0)
        std_b1.place(x=200, y=100, width=250, height=190)

        std_b1_1 = Button(bg_img, command=self.student_pannels, text="Add Students", cursor="hand2",
                          font=("tahoma", 15, "bold"), bg="white", fg="black", borderwidth=0)
        std_b1_1.place(x=200, y=260, width=250, height=45)

        # ------------------ Face Recognition Button ------------------
        det_img_btn = Image.open(r"images/recog.png")
        det_img_btn = det_img_btn.resize((250, 190), Image.Resampling.LANCZOS)
        self.det_img1 = ImageTk.PhotoImage(det_img_btn)

        det_b1 = Button(bg_img, command=self.face_rec, image=self.det_img1, cursor="hand2", borderwidth=0)
        det_b1.place(x=480, y=100, width=250, height=190)

        det_b1_1 = Button(bg_img, command=self.face_rec, text="Face Recognition", cursor="hand2",
                          font=("tahoma", 15, "bold"), bg="white", fg="black", borderwidth=0)
        det_b1_1.place(x=480, y=260, width=250, height=45)

        # ------------------ Manage Students Button ------------------
        manage_img_btn = Image.open(r"images/manage.png")
        manage_img_btn = manage_img_btn.resize((250, 190), Image.Resampling.LANCZOS)
        self.manage_img1 = ImageTk.PhotoImage(manage_img_btn)

        manage_b1 = Button(bg_img, command=self.manage_std, image=self.manage_img1, cursor="hand2", borderwidth=0)
        manage_b1.place(x=800, y=100, width=250, height=190)

        manage_b1_1 = Button(bg_img, command=self.manage_std, text="Manage Students", cursor="hand2",
                             font=("tahoma", 15, "bold"), bg="white", fg="black", borderwidth=0)
        manage_b1_1.place(x=800, y=260, width=250, height=45)

        # ------------------ Exit Button ------------------
        exi_b1_1 = Button(f_lb1, command=self.close, text="Exit", cursor="hand2",
                          font=("tahoma", 13, "bold"), bg="white", fg="black")
        exi_b1_1.place(x=1100, y=45, width=120, height=45)

    # ================== Function to Open Images Folder ==================
    @staticmethod
    def open_img():
        os.startfile("dataset")

    # ================== Button Functions ==================
    def student_pannels(self):
        self.new_window = Toplevel(self.root)
        self.app = RegisterStudent(self.new_window)

    def face_rec(self):
        self.new_window = Toplevel(self.root)
        self.app = FaceRecognition(self.new_window)

    def manage_std(self):
        self.new_window = Toplevel(self.root)
        self.app = ManageStudent(self.new_window)

    def close(self):
        self.root.destroy()

    def on_closing(self):
        if messagebox.askokcancel("Quit", "Are you sure you want to quit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    obj = FaceRecognitionSystem(root)
    root.mainloop()
