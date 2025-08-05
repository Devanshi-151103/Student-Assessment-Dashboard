import sqlite3
from tkinter import *
from PIL import Image,ImageTk #pip install pillow
from tkinter import ttk,messagebox

class CourseClass:
    def __init__(self,root):
        self.root=root
        self.root.title("Result Management System")
        self.root.geometry("1100x420+100+175")   
        self.root.config(bg="white")
        self.root.focus_force()
        

         #===Title====
        title=Label(self.root,text="Manage Course Details",font=("Times New Roman",20,"bold"),bg="#033054",fg="white").place(x=10,y=15,width=1080,height=35)
        #=====Variables====
        self.var_course=StringVar()
        self.var_duration=StringVar()
        self.var_charges=StringVar()

        #===Widgets===
        lbl_courseName=Label(self.root,text="Course Name",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=60)
        lbl_duration=Label(self.root,text="Duration",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=100)
        lbl_changes=Label(self.root,text="Charges",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=140)
        lbl_description=Label(self.root,text="Description",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=180)
        
        #===Entry Fields=====
        self.txt_courseName=Entry(self.root,textvariable=self.var_course,font=("Times New Roman",15,'bold'),bg='lightyellow')
        self.txt_courseName.place(x=150,y=60,width=200)
        txt_duration=Entry(self.root,textvariable=self.var_duration,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=150,y=100,width=200)
        txt_changes=Entry(self.root,textvariable=self.var_charges,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=150,y=140,width=200)
        self.txt_description=Text(self.root,font=("Times New Roman",15,'bold'),bg='lightyellow')
        self.txt_description.place(x=150,y=180,width=400,height=120)
        
        #===buttons====
        self.btn_add=Button(self.root,text='Save',font=("Times New Roman",15,"bold"),bg="#2196f3",fg="white",cursor="hand2",command=self.add)
        self.btn_add.place(x=150,y=340,width=90,height=40)
        self.btn_add=Button(self.root,text='Update',font=("Times New Roman",15,"bold"),bg="#4caf50",fg="white",cursor="hand2",command=self.update)
        self.btn_add.place(x=250,y=340,width=90,height=40)
        self.btn_add=Button(self.root,text='Delete',font=("Times New Roman",15,"bold"),bg="#f44336",fg="white",cursor="hand2",command=self.delete)
        self.btn_add.place(x=350,y=340,width=90,height=40)
        self.btn_add=Button(self.root,text='Clear',font=("Times New Roman",15,"bold"),bg="#607d8b",fg="white",cursor="hand2",command=self.clear)
        self.btn_add.place(x=450,y=340,width=90,height=40)

        #=====Search Panel=====
        self.var_search=StringVar()
        lbl_search_courseName=Label(self.root,text="Search By | Course Name",font=("Times New Roman",15,'bold'),bg='white').place(x=570,y=60)
        txt_search_courseName=Entry(self.root,textvariable=self.var_search,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=800,y=60,width=170)
        btn_search=Button(self.root,text='Search',font=("Times New Roman",15,"bold"),bg="#03a9f4",fg="white",cursor="hand2",command=self.search).place(x=980,y=60,width=90,height=28)
        #====Content======
        self.C_Frame = Frame(self.root, bd=2, relief=RIDGE)
        self.C_Frame.place(x=580, y=100, width=495, height=300)
        

        scrolly=Scrollbar(self.C_Frame,orient=VERTICAL)
        scrollx=Scrollbar(self.C_Frame,orient=HORIZONTAL)
        
        self.CourseTable = ttk.Treeview(self.C_Frame, columns=("cid", "name", "duration", "charges", "description"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)
        
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("cid", text="Course ID")
        self.CourseTable.heading("name", text="Course Name")
        self.CourseTable.heading("duration", text="Duration")
        self.CourseTable.heading("charges", text="Charges")
        self.CourseTable.heading("description", text="Description")
        self.CourseTable["show"]='headings'
        self.CourseTable.column("cid", width=100)
        self.CourseTable.column("name", width=100)
        self.CourseTable.column("duration", width=100)
        self.CourseTable.column("charges", width=100)
        self.CourseTable.column("description", width=140)
        self.CourseTable.pack(fill=BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>",self.get_data)


        self.show()

    #===================================
    #===Functions====

   
    def clear(self):
        self.show()
        self.var_course.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.var_search.set("")
        self.txt_description.delete('1.0',END)
        self.txt_courseName.config(state=NORMAL)
 
 
    def delete(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor() 
        try:
           if self.var_course.get() == "":
            messagebox.showerror("Error", "Course Name should be required", parent=self.root)
           else:
               cur.execute("SELECT * FROM course WHERE name = ?", (self.var_course.get(),))
               row = cur.fetchone()
               if row==None:
                    messagebox.showerror("Error","Please select course from the list first", parent=self.root)
               else:
                    op=messagebox.askyesno("Confirm", "Do you want to delete this course?", parent=self.root)
                    if op==True:
                        cur.execute("DELETE FROM course WHERE name = ?", (self.var_course.get(),))
                        con.commit()
                        messagebox.showinfo("Delete", "Course Deleted Successfully", parent=self.root)
                        self.clear()
                        
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        
        

    def get_data(self,event):
        self.txt_courseName.config(state='readonly')
        self.txt_courseName
        r=self.CourseTable.focus()
        content=self.CourseTable.item(r)
        row=content["values"]
        # print(row)
        self.var_course.set(row[1])
        self.var_duration.set(row[2])
        self.var_charges.set(row[3])
       # self.txt_description.set(row[1])
        self.txt_description.delete('1.0',END)
        self.txt_description.insert(END,row[4])




    def add(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor() 
        try:
           if self.var_course.get() == "":
            messagebox.showerror("Error", "Course Name should be required", parent=self.root)
           else:
               cur.execute("SELECT * FROM course WHERE name = ?", (self.var_course.get(),))
               row = cur.fetchone()
               if row!=None:
                     messagebox.showerror("Error","Course Name already present", parent=self.root)
               else:
                    cur.execute("insert into course(name,duration,charges,description) values(?,?,?,?)",(
                       self.var_course.get(),
                       self.var_duration.get(),
                       self.var_charges.get(),
                       self.txt_description.get("1.0",END)
                    ))

                    con.commit()
                    messagebox.showinfo("Success", "Course Added Successfully", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)

    def update(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_course.get() == "":
                messagebox.showerror("Error", "Course Name should be required", parent=self.root)
            else:
                cur.execute("SELECT * FROM course WHERE name = ?", (self.var_course.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Course not found. Please select from the list.", parent=self.root)
                else:
                  cur.execute("UPDATE course SET name=?, duration=?, charges=?, description=? WHERE name=?", (
                    self.var_course.get(),
                    self.var_duration.get(),
                    self.var_charges.get(),
                    self.txt_description.get("1.0", END),
                    self.var_course.get()
                  ))

                  con.commit()
                  messagebox.showinfo("Success", "Course Updated Successfully", parent=self.root)
                  self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
 



    def show(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
           cur.execute("SELECT * FROM course")
           rows = cur.fetchall()
           self.CourseTable.delete(*self.CourseTable.get_children())
           for row in rows:
              self.CourseTable.insert('',END,values=row)
        
        except Exception as ex:
           messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)

    
    
    def search(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
           cur.execute(f"SELECT * FROM course WHERE name LIKE '%{self.var_search.get()}%'")
           rows = cur.fetchall()
           self.CourseTable.delete(*self.CourseTable.get_children())
           for row in rows:
              self.CourseTable.insert('',END,values=row)
        
        except Exception as ex:
           messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)





if __name__=="__main__":
    root=Tk()
    obj=CourseClass(root)
    root.mainloop()