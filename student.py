import sqlite3
from tkinter import *
from PIL import Image,ImageTk #pip install pillow
from tkinter import ttk,messagebox

class studentClass:
    def __init__(self,root):
        self.root=root
        self.root.title("Result Management System")
        self.root.geometry("1100x420+100+175")   
        self.root.config(bg="white")
        self.root.focus_force()
        

         #===Title====
        title=Label(self.root,text="Manage Student Details",font=("Times New Roman",20,"bold"),bg="#033054",fg="white").place(x=10,y=15,width=1080,height=35)
        #=====Variables====
        self.var_roll=StringVar()
        self.var_name=StringVar()
        self.var_email=StringVar()
        self.var_gender=StringVar()
        self.var_dob=StringVar()
        self.var_contact=StringVar()
        self.var_course=StringVar()
        self.var_contact=StringVar()
        self.var_course=StringVar()
        self.var_a_date=StringVar()
        self.var_city=StringVar()
        self.var_state=StringVar()
        self.var_pin=StringVar()

        #===Widgets=
        #===columns1
        lbl_roll=Label(self.root,text="Roll No.",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=60)
        lbl_Name=Label(self.root,text="Name",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=100)
        lbl_email=Label(self.root,text="Email",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=140)
        lbl_gender=Label(self.root,text="Gender",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=180)

        lbl_state=Label(self.root,text="State",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=220)
        txt_state=Entry(self.root,textvariable=self.var_state,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=100,y=220,width=180)
      
      
       
       
       
       
        lbl_address=Label(self.root,text="State",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=260)
       
       
       
       
       
       
        #===Entry Fields=====
        self.txt_roll=Entry(self.root,textvariable=self.var_roll,font=("Times New Roman",15,'bold'),bg='lightyellow')
        self.txt_roll.place(x=100,y=60,width=180)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=100,y=100,width=180)
        txt_email=Entry(self.root,textvariable=self.var_email,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=100,y=140,width=180)
        self.txt_gender=ttk.Combobox(self.root,textvariable=self.var_gender,value=("Select","Male","Female","Other"),font=("Times New Roman",15,'bold'),state='readonly',justify=CENTER)
        self.txt_gender.place(x=100,y=180,width=180)
        self.txt_gender.current(0)
        
        #=====columns 2=====
        lbl_dob=Label(self.root,text="D.O.B.",font=("Times New Roman",15,'bold'),bg='white').place(x=300,y=60)
        lbl_contact=Label(self.root,text="Contact",font=("Times New Roman",15,'bold'),bg='white').place(x=300,y=100)
        lbl_addmission=Label(self.root,text="Addmission",font=("Times New Roman",15,'bold'),bg='white').place(x=300,y=140)
        lbl_course=Label(self.root,text="Course",font=("Times New Roman",15,'bold'),bg='white').place(x=300,y=180)
        lbl_city=Label(self.root,text="City",font=("Times New Roman",15,'bold'),bg='white').place(x=300,y=220)
        txt_city=Entry(self.root,textvariable=self.var_city,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=410,y=220,width=160)
      

        
        #======Entry Fields=====
        self.course_list=[]
        self.fetch_course()
        txt_dob=Entry(self.root,textvariable=self.var_dob,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=410,y=60,width=160)
        txt_contact=Entry(self.root,textvariable=self.var_contact,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=410,y=100,width=160)
        txt_addmission=Entry(self.root,textvariable=self.var_a_date,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=410,y=140,width=160)
        self.txt_course=ttk.Combobox(self.root,textvariable=self.var_course,value=self.course_list,font=("Times New Roman",15,'bold'),state='readonly',justify=CENTER)
        self.txt_course.place(x=410,y=180,width=160)
        self.txt_course.set("Select")
        
        #========Text Area========
        lbl_address=Label(self.root,text="Address",font=("Times New Roman",15,'bold'),bg='white').place(x=10,y=260)
        self.txt_address = Text(self.root, font=("Times New Roman", 15, 'bold'), bg='lightyellow')
        self.txt_address.place(x=100, y=270, width=470, height=60)

        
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
        lbl_search_roll=Label(self.root,text="Search By | Roll No.",font=("Times New Roman",15,'bold'),bg='white').place(x=590,y=57)
        txt_search_roll=Entry(self.root,textvariable=self.var_search,font=("Times New Roman",15,'bold'),bg='lightyellow').place(x=800,y=60,width=170)
        btn_search=Button(self.root,text='Search',font=("Times New Roman",15,"bold"),bg="#03a9f4",fg="white",cursor="hand2",command=self.search).place(x=980,y=60,width=90,height=28)
        #====Content======
        self.C_Frame = Frame(self.root, bd=2, relief=RIDGE)
        self.C_Frame.place(x=580, y=100, width=495, height=300)
        

        scrolly=Scrollbar(self.C_Frame,orient=VERTICAL)
        scrollx=Scrollbar(self.C_Frame,orient=HORIZONTAL)
        
        self.CourseTable = ttk.Treeview(self.C_Frame, columns=("roll", "name", "email", "gender", "dob","contact","admission","course","state","city","address"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)
        
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("roll", text="Roll No.")
        self.CourseTable.heading("name", text="Name")
        self.CourseTable.heading("email", text="Email")
        self.CourseTable.heading("gender", text="Gender")
        self.CourseTable.heading("dob", text="D.O.B")
        self.CourseTable.heading("contact", text="Contact")
        self.CourseTable.heading("admission", text="Admission")
        self.CourseTable.heading("course", text="Course")
        self.CourseTable.heading("state",text="State")
        self.CourseTable.heading("city",text="City")
        self.CourseTable.heading("address",text="Address")
        
      
      
      
        self.CourseTable["show"]='headings'
        self.CourseTable.column("roll", width=100)
        self.CourseTable.column("name", width=100)
        self.CourseTable.column("email", width=150)
        self.CourseTable.column("gender", width=70)
        self.CourseTable.column("dob", width=100)
        self.CourseTable.column("contact", width=100)
        self.CourseTable.column("admission", width=140)
        self.CourseTable.column("course", width=100)
        self.CourseTable.column("state", width=100)
        self.CourseTable.column("city", width=100)
        self.CourseTable.column("address", width=140)
        
        
      
        
        
        self.CourseTable.pack(fill=BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>",self.get_data)


        self.show()
        

    #===================================
    #===Functions====

   
    def clear(self):
        self.show()
        self.var_roll.set(""),
        self.var_name.set(""),
        self.var_email.set(""),
        self.var_gender.set("Select"),
        self.var_dob.set(""),
        self.var_contact.set(""),
        self.var_a_date.set(""),
        self.var_course.set("Select"),  
        self.var_state.set(""),                       
        self.var_city.set(""),                       
        self.txt_address.delete("1.0",END)
        self.txt_roll.config(state='normal')
        self.var_search.set("")
 
    def delete(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor() 
        try:
           if self.var_roll.get() == "":
            messagebox.showerror("Error", "Roll No. should be required", parent=self.root)
           else:
               cur.execute("SELECT * FROM student WHERE roll = ?", (self.var_roll.get(),))
               row = cur.fetchone()
               if row==None:
                    messagebox.showerror("Error","Please select student from the list first", parent=self.root)
               else:
                    op=messagebox.askyesno("Confirm", "Do you want to delete?", parent=self.root)
                    if op==True:
                        cur.execute("DELETE FROM student WHERE roll = ?", (self.var_roll.get(),))
                        con.commit()
                        messagebox.showinfo("Delete", "Student Deleted Successfully", parent=self.root)
                        self.clear()
                        
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        
        

    def get_data(self,event):
        self.txt_roll.config(state='readonly')
        self.txt_roll
        r=self.CourseTable.focus()
        content=self.CourseTable.item(r)
        row=content["values"]
        self.var_roll.set(row[0]),
        self.var_name.set(row[1]),
        self.var_email.set(row[2]),
        self.var_gender.set(row[3]),
        self.var_dob.set(row[4]),
        self.var_contact.set(row[5]),
        self.var_a_date.set(row[6]),
        self.var_course.set(row[7]),  
        self.var_state.set(row[8]),                       
        self.var_city.set(row[9]),                       
        self.txt_address.delete("1.0",END)
        self.txt_address.insert(END,row[10])
              


    def add(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor() 
        try:
           if self.var_roll.get() == "":
            messagebox.showerror("Error", "Roll Number should be required", parent=self.root)
           else:
               cur.execute("SELECT * FROM student WHERE roll=?", (self.var_roll.get(),))
               row = cur.fetchone()
               if row!=None:
                     messagebox.showerror("Error","Roll No already present", parent=self.root)
               else:
                    cur.execute("insert into student(roll,name, email, gender,dob,contact,admission ,course ,state ,city ,address) values(?,?,?,?,?,?,?,?,?,?,?)",(
                       self.var_roll.get(),
                       self.var_name.get(),
                       self.var_email.get(),
                       self.var_gender.get(),
                       self.var_dob.get(),
                       self.var_contact.get(),
                       self.var_a_date.get(),
                       self.var_course.get(),  
                       self.var_state.get(),                       
                       self.var_city.get(),                       
                       self.txt_address.get("1.0",END)
                    ))

                    con.commit()
                    messagebox.showinfo("Success", "Student Added Successfully", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)

    def update(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Roll NO. should be required", parent=self.root)
            else:
                cur.execute("SELECT * FROM student WHERE roll= ?", (self.var_roll.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Select student from the list", parent=self.root)
                else:
                  cur.execute("UPDATE student SET name=?, email=?, gender=?,dob=?,contact=?,admission=?,course=? ,state=?,city =?,address=? where roll=?",(
                       self.var_name.get(),
                       self.var_email.get(),
                       self.var_gender.get(),
                       self.var_dob.get(),
                       self.var_contact.get(),
                       self.var_a_date.get(),
                       self.var_course.get(),  
                       self.var_state.get(),                       
                       self.var_city.get(),                       
                       self.txt_address.get("1.0",END),
                       self.var_roll.get(),
                  ))

                  con.commit()
                  messagebox.showinfo("Success", "Student Updated Successfully", parent=self.root)
                  self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
 



    def show(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
           cur.execute("SELECT * FROM student")
           rows = cur.fetchall()
           self.CourseTable.delete(*self.CourseTable.get_children())
           for row in rows:
              self.CourseTable.insert('',END,values=row)
        
        except Exception as ex:
           messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
           
           
    def fetch_course(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
           cur.execute("SELECT name FROM course")
           rows = cur.fetchall()
           if len(rows)>0:
                  for row in rows:
                       self.course_list.append(row[0])
        except Exception as ex:
           messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)

    
    
    def search(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()
            search_value = self.var_search.get().strip()
            cur.execute("SELECT * FROM student WHERE roll = ?", (search_value,))
            row = cur.fetchone()
            if row is not None:
                self.CourseTable.delete(*self.CourseTable.get_children())
                self.CourseTable.insert('', END, values=row)
            else:
                messagebox.showerror("Error", "No Record Found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()





if __name__=="__main__":
    root=Tk()
    obj=studentClass(root)
    root.mainloop()