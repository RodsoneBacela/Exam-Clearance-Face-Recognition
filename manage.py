from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
import os

class ManageStudent:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x900+0+0")
        self.root.title("Student Panel")

        # Variables
        self.var_std_name = StringVar()
        self.var_std_lname = StringVar()
        self.var_std_id = StringVar()
        self.var_college = StringVar()
        self.var_program = StringVar()
        self.var_clearance = StringVar()
        self.var_radio1 = StringVar()

        # Images
        img = Image.open(r"images/banner.png")
        img = img.resize((1366, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        bg1 = Image.open(r"images/main.png")
        bg1 = bg1.resize((1366, 1000), Image.LANCZOS)
        self.photobg1 = ImageTk.PhotoImage(bg1)
        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=1000)

        # Main Frame
        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=5, y=30, width=1350, height=1000)

        # Current Course Frame
        current_course_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Update details",
                                          font=("verdana", 12, "bold"), fg="red")
        current_course_frame.place(x=60, y=0, width=1200, height=200)

        # Labels and Entries
        student_id_label = Label(current_course_frame, text="Student ID:", font=("verdana", 12, "bold"), fg="black",
                                 bg="white")
        student_id_label.grid(row=0, column=0, padx=5, pady=15, sticky=W)
        student_id_entry = ttk.Entry(current_course_frame, textvariable=self.var_std_id, width=15,
                                     font=("verdana", 12, "bold"))
        student_id_entry.grid(row=1, column=0, padx=1, pady=5, sticky=W)

        student_name_label = Label(current_course_frame, text="Student Name:", font=("verdana", 12, "bold"),
                                   fg="black", bg="white")
        student_name_label.grid(row=0, column=1, padx=5, pady=15, sticky=W)
        student_name_entry = ttk.Entry(current_course_frame, textvariable=self.var_std_name, width=15,
                                       font=("verdana", 12, "bold"))
        student_name_entry.grid(row=1, column=1, padx=1, pady=1, sticky=W)

        student_lname_label = Label(current_course_frame, text="Student Surname:", font=("verdana", 12, "bold"),
                                    fg="black", bg="white")
        student_lname_label.grid(row=0, column=2, padx=5, pady=15, sticky=W)
        student_lname_entry = ttk.Entry(current_course_frame, textvariable=self.var_std_lname, width=15,
                                        font=("verdana", 12, "bold"))
        student_lname_entry.grid(row=1, column=2, padx=1, pady=1, sticky=W)

        # College and Program
        def populate_college(event):
            selected_college = self.var_college.get()
            programs = ("Select Program",)
            if selected_college == "CBPLG":
                programs = ("Select Program", "Accounting", "Business Management", "Public Administration", "Economics", "Marketing")
            elif selected_college == "CEAS":
                programs = ("Select Program", "Computer Science", "Computer Information System", "Software Engineering", "Artificial Intelligence")
            elif selected_college == "CHANS":
                programs = ("Select Program", "Health Services", "Medical Laboratory", "Agribusiness", "Agriculture")
            elif selected_college == "CSSTH":
                programs = ("Select Program", "Education", "International Relation", "Theology", "Divinity", "Social Work", "Psychology", "Journalism")
            elif selected_college == "SCHOOL OF LAW":
                programs = ("Select Program", "Law Honours")
            self.var_program.set(programs[0])
            program_combo["values"] = programs

        college_label = Label(current_course_frame, text="College", font=("verdana", 12, "bold"), bg="white", fg="black")
        college_label.grid(row=0, column=3, padx=5, pady=10, sticky=W)
        college_combo = ttk.Combobox(current_course_frame, textvariable=self.var_college, width=15,
                                     font=("verdana", 12, "bold"), state="readonly")
        college_combo["values"] = ("Select Department", "CBPLG", "CEAS", "CHANS", "CSSTH", "SCHOOL OF LAW")
        college_combo.current(0)
        college_combo.grid(row=1, column=3, padx=5, pady=1, sticky=W)
        college_combo.bind("<<ComboboxSelected>>", populate_college)

        program_label = Label(current_course_frame, text="Program", font=("verdana", 12, "bold"), bg="white", fg="black")
        program_label.grid(row=0, column=4, padx=5, pady=10, sticky=W)
        program_combo = ttk.Combobox(current_course_frame, textvariable=self.var_program, width=15,
                                     font=("verdana", 12, "bold"), state="readonly")
        program_combo.grid(row=1, column=4, padx=5, pady=1, sticky=W)

        clearance_label = Label(current_course_frame, text="Clearance Status", font=("verdana", 12, "bold"), bg="white", fg="black")
        clearance_label.grid(row=0, column=5, padx=5, pady=10, sticky=W)
        clearance_combo = ttk.Combobox(current_course_frame, textvariable=self.var_clearance, width=15,
                                       font=("verdana", 12, "bold"), state="readonly")
        clearance_combo["values"] = ("Cleared", "Not Cleared")
        clearance_combo.current(0)
        clearance_combo.grid(row=1, column=5, padx=5, pady=1, sticky=W)

        # Radio Buttons
        radiobtn1 = ttk.Radiobutton(current_course_frame, text="Take Photo Sample", variable=self.var_radio1, value="Yes")
        radiobtn1.grid(row=2, column=0, padx=5, pady=5, sticky=W)
        radiobtn2 = ttk.Radiobutton(current_course_frame, text="No Photo Sample", variable=self.var_radio1, value="No")
        radiobtn2.grid(row=2, column=1, padx=5, pady=5, sticky=W)

        # Buttons Frame
        btn_frame = Frame(current_course_frame, bd=2, bg="white", relief=RIDGE)
        btn_frame.place(x=380, y=100, width=340, height=50)

        update_btn = Button(btn_frame, command=self.update_data, text="Update", width=7,
                            font=("verdana", 12, "bold"), fg="white", bg="green")
        update_btn.grid(row=0, column=0, padx=5, pady=8)

        take_photo_btn = Button(btn_frame, command=self.generate_dataset, text="Take Pic", width=9,
                                font=("verdana", 12, "bold"), fg="white", bg="black")
        take_photo_btn.grid(row=0, column=1, padx=5, pady=10)

        update_photo_btn = Button(btn_frame, text="Update Pic", width=9, font=("verdana", 12, "bold"), fg="white",
                                  bg="green")
        update_photo_btn.grid(row=0, column=2, padx=5, pady=10)

        # Table Frame
        table_frame = Frame(main_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=60, y=340, width=1200, height=360)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.student_table = ttk.Treeview(table_frame, column=("student_id", "student_fname", "student_lname",
                                                               "college", "program", "clearance_status"),
                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("student_id", text="Student ID")
        self.student_table.heading("student_fname", text="Student Name")
        self.student_table.heading("student_lname", text="Student Surname")
        self.student_table.heading("college", text="College")
        self.student_table.heading("program", text="Program")
        self.student_table.heading("clearance_status", text="Clearance Status")
        self.student_table["show"] = "headings"

        self.student_table.pack(fill=BOTH, expand=1)

        self.fetch_data()
        self.student_table.bind("<ButtonRelease>", self.get_cursor)


if __name__ == "__main__":
    root = Tk()
    obj = ManageStudent(root)
    root.mainloop()
