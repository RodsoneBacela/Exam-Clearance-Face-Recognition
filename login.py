import tkinter as tk
from tkinter import messagebox
import mysql.connector

from PIL import Image, ImageTk
import PIL.Image
import PIL.ImageTk


class LoginScreen:
    def __init__(self, root):
        self.bg_image = None
        self.root = root
        self.root.title("Login Screen")
        self.root.geometry("1280x760")

        self.username = tk.StringVar()
        self.password = tk.StringVar()

        self.set_background_image()
        self.create_widgets()

        self.create_widgets()

    def set_background_image(self):
        img = PIL.Image.open("images/login.png")
        img = img.resize((1280, 760), Image.Resampling.LANCZOS) 
        self.bg_image = PIL.ImageTk.PhotoImage(img)

        bg_label = tk.Label(self.root, image=self.bg_image)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    def create_widgets(self):

        # Use self.root instead of root
        login = tk.Frame(self.root, bd=2, bg="#c22222")
        login.place(x=50, y=250, width=600, height=300)

        # Username Label
        username_label = tk.Label(login, text="Username:", font=("Arial", 14), fg="white", bg="#c22222")
        username_label.grid(row=2, column=2, padx=20, pady=10, sticky="w")

        # Username Entry
        username_entry = tk.Entry(login, textvariable=self.username, font=("Arial", 14), width=20)
        username_entry.grid(row=3, column=2, padx=20, pady=5)

        # Password Label
        password_label = tk.Label(login, text="Password:", font=("Arial", 14), fg="white", bg="#c22222")
        password_label.grid(row=4, column=2, padx=20, pady=10, sticky="w")

        # Password Entry
        password_entry = tk.Entry(login, textvariable=self.password, font=("Arial", 14), show='*')
        password_entry.grid(row=5, column=2, padx=20, pady=5)

        # Login Button
        login_button = tk.Button(login, text="Login", command=self.login_attempt,
                                font=("Arial", 14, "bold"), width=15, height=1, bg="black", fg="white", borderwidth=0)
        login_button.grid(row=6, column=2, padx=20, pady=30)


    def login_attempt(self):
        # Database connection details (replace with your own)
        db_host = "localhost"
        db_user = "root"
        db_password = ""
        db_name = "au_clearance"

        # Connect to database
        try:
            conn = mysql.connector.connect(host=db_host, user=db_user, password=db_password, database=db_name)
            mycursor = conn.cursor()

            # Prepare SQL query to check credentials
            sql = "SELECT user_name,password FROM users WHERE user_name = %s AND password = %s"
            val = (self.username.get(), self.password.get())

            mycursor.execute(sql, val)
            row = mycursor.fetchone()

            if row:
                # Login successful, open main.py (replace with your actual logic)
                messagebox.showinfo("Success", "Login Successful ")
                # Assuming main.py is a Python script in the same directory
                import main
                main.FaceRecognitionSystem(self.root)  # Call the main function from main.py

            else:
                messagebox.showerror("Error", "Invalid Username or Password!")

            conn.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database connection error: {err}")


if __name__ == "__main__":
    root = tk.Tk()
    login_screen = LoginScreen(root)
    root.mainloop()
