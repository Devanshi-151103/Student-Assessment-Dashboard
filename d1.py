from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import studentClass
from result import resultClass
from report import reportClass
import sqlite3
import os
import math
from datetime import datetime


class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Assessment Dashboard")
        self.root.geometry("1275x640+0+0")
        self.root.config(bg="white")

        # ===icons===
        self.logo_dash = ImageTk.PhotoImage(file=os.path.join("images", "logo_p.png"))

        # ===Title====
        title = Label(self.root, text="Student Assessment Dashboard", padx=10, compound=LEFT, image=self.logo_dash,
                      font=("goudy old style", 20, "bold"), bg="#033054", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)

        # ===Menu Frame====
        M_Frame = LabelFrame(self.root, text="Menus", font=("times new roman", 15), bg="white")
        M_Frame.place(x=10, y=70, width=1256, height=85)

        Button(M_Frame, text="Course", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_course).place(x=15, y=5, width=200, height=40)
        Button(M_Frame, text="Student", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_student).place(x=230, y=5, width=200, height=40)
        Button(M_Frame, text="Result", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_result).place(x=445, y=5, width=200, height=40)
        Button(M_Frame, text="View Student Result", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_report).place(x=655, y=5, width=200, height=40)
        Button(M_Frame, text="Logout", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.logout).place(x=865, y=5, width=190, height=40)
        Button(M_Frame, text="Exit", font=("goudy old style", 15, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.root.destroy).place(x=1065, y=5, width=180, height=40)

        # ===Analog Clock===
        self.clock_canvas = Canvas(self.root, width=400, height=400, bg="white", bd=0, highlightthickness=0)
        self.clock_canvas.place(x=20, y=170)

        self.clock_bg = Image.open("images/c.png")
        self.clock_bg = self.clock_bg.resize((380, 400), Image.Resampling.LANCZOS)
        self.clock_bg = ImageTk.PhotoImage(self.clock_bg)
        self.clock_canvas.create_image(0, 0, image=self.clock_bg, anchor="nw")

        self.clock_center_x = 200
        self.clock_center_y = 200
        self.clock_radius = 180
        self.update_clock()

        # ===Dashboard Background===
        self.bg_img = Image.open(os.path.join("images", "bg.png"))
        self.bg_img = self.bg_img.resize((830, 295), Image.Resampling.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)

        self.lbl_bg = Label(self.root, image=self.bg_img)
        self.lbl_bg.place(x=430, y=170, width=800, height=290)

        # ===Update Detail Labels===
        self.lbl_course = Label(self.root, text="Total Courses\n[ 0 ]", font=("goudy old style", 20),
                                bd=10, relief=GROOVE, bg="#e43b06", fg="white")
        self.lbl_course.place(x=430, y=480, width=250, height=90)

        self.lbl_student = Label(self.root, text="Total Students\n[ 0 ]", font=("goudy old style", 20),
                                 bd=10, relief=GROOVE, bg="#0676ad", fg="white")
        self.lbl_student.place(x=700, y=480, width=250, height=90)

        self.lbl_result = Label(self.root, text="Total Results\n[ 0 ]", font=("goudy old style", 20),
                                bd=10, relief=GROOVE, bg="#038074", fg="white")
        self.lbl_result.place(x=980, y=480, width=250, height=90)

        # ===Footer===
        footer = Label(self.root, text="SAD- Student Assessment Dashboard\nContact Us for any Technical Issue: 918707393742",
                       font=("goudy old style", 12), bg="#262626", fg="white")
        footer.pack(side=BOTTOM, fill=X)

        self.update_details()

    # ====== Clock Update ======
    def update_clock(self):
        self.clock_canvas.delete("hands")
        now = datetime.now()
        hour = now.hour % 12
        minute = now.minute
        second = now.second

        hour_angle = math.radians((hour + minute / 60) * 30 - 90)
        minute_angle = math.radians((minute + second / 60) * 6 - 90)
        second_angle = math.radians(second * 6 - 90)

        # Hour hand
        hour_len = self.clock_radius * 0.5
        hour_x = self.clock_center_x + hour_len * math.cos(hour_angle)
        hour_y = self.clock_center_y + hour_len * math.sin(hour_angle)
        self.clock_canvas.create_line(self.clock_center_x, self.clock_center_y, hour_x, hour_y,
                                      width=6, fill="white", tags="hands")

        # Minute hand
        min_len = self.clock_radius * 0.7
        min_x = self.clock_center_x + min_len * math.cos(minute_angle)
        min_y = self.clock_center_y + min_len * math.sin(minute_angle)
        self.clock_canvas.create_line(self.clock_center_x, self.clock_center_y, min_x, min_y,
                                      width=4, fill="#00bfff", tags="hands")

        # Second hand
        sec_len = self.clock_radius * 0.9
        sec_x = self.clock_center_x + sec_len * math.cos(second_angle)
        sec_y = self.clock_center_y + sec_len * math.sin(second_angle)
        self.clock_canvas.create_line(self.clock_center_x, self.clock_center_y, sec_x, sec_y,
                                      width=2, fill="#ff4500", tags="hands")

        # Center
        self.clock_canvas.create_oval(self.clock_center_x - 5, self.clock_center_y - 5,
                                      self.clock_center_x + 5, self.clock_center_y + 5,
                                      fill="white", tags="hands")

        self.root.after(1000, self.update_clock)

    # ====== Dashboard Counts ======
    def update_details(self):
        try:
            con = sqlite3.connect('rms.db')
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM course")
            self.lbl_course.config(text=f"Total Courses\n[ {cur.fetchone()[0]} ]")

            cur.execute("SELECT COUNT(*) FROM student")
            self.lbl_student.config(text=f"Total Students\n[ {cur.fetchone()[0]} ]")

            cur.execute("SELECT COUNT(*) FROM result")
            self.lbl_result.config(text=f"Total Results\n[ {cur.fetchone()[0]} ]")

            con.close()
        except Exception as ex:
            print("Error updating details:", ex)

    def logout(self):
        from tkinter import messagebox
        if messagebox.askyesno("Logout", "Do you really want to logout?", parent=self.root):
            self.root.destroy()
            os.system("python login.py")

    def add_course(self):
        if not hasattr(self, 'course_win') or not self.course_win.winfo_exists():
            self.course_win = Toplevel(self.root)
            self.course_obj = CourseClass(self.course_win)

    def add_student(self):
        if not hasattr(self, 'student_win') or not self.student_win.winfo_exists():
            self.student_win = Toplevel(self.root)
            self.student_obj = studentClass(self.student_win)

    def add_result(self):
        if not hasattr(self, 'result_win') or not self.result_win.winfo_exists():
            self.result_win = Toplevel(self.root)
            self.result_obj = resultClass(self.result_win)

    def add_report(self):
        if not hasattr(self, 'report_win') or not self.report_win.winfo_exists():
            self.report_win = Toplevel(self.root)
            self.report_obj = reportClass(self.report_win)


if __name__ == "__main__":
    root = Tk()
    app = RMS(root)
    root.mainloop()
