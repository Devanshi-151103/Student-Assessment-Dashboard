import sqlite3
from tkinter import *
from PIL import Image,ImageTk #pip install pillow
from tkinter import ttk,messagebox

class reportClass:
    def __init__(self,root):
        self.root=root
        self.root.title("Result Management System")
        self.root.geometry("1100x420+100+175")   
        self.root.config(bg="white")
        self.root.focus_force()
        

         #===Title====
        title=Label(self.root,text="View Student Result ",font=("Times New Roman",20,"bold"),bg="orange",fg="#262626").place(x=10,y=15,width=1080,height=50)
         
         #=====search=======
        self.var_search=StringVar()
        self.var_id=''

        lbl_search=Label(self.root,text="Search by Roll No.",font=("Times New Roman",17,"bold"),bg="white").place(x=300,y=100)
        txt_search=Entry(self.root,textvariable=self.var_search,font=("Times New Roman",17,),bg="lightyellow").place(x=510,y=100,width=120)
        btn_search=Button(self.root,text='Search',font=("Times New Roman",15,"bold"),bg="#03a9f4",fg="white",cursor="hand2",command=self.search).place(x=640,y=100,width=110,height=28)
        btn_clear=Button(self.root,text='Clear',font=("Times New Roman",15,"bold"),bg="gray",fg="white",cursor="hand2",command=self.clear).place(x=760,y=100,width=100,height=28)
     

        #======result_labels======
        lbl_roll=Label(self.root,text="Roll No",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=100,y=180,width=150,height=40)
        lbl_name=Label(self.root,text="Name",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=250,y=180,width=150,height=40)
        lbl_course=Label(self.root,text="Course",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=400,y=180,width=150,height=40)
        lbl_marks=Label(self.root,text="Marks Obtained",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=550,y=180,width=160,height=40)
        lbl_full=Label(self.root,text="Total Marks",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=710,y=180,width=150,height=40)
        lbl_per=Label(self.root,text="Percentage",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=860,y=180,width=150,height=40)
        
        
        self.roll=Label(self.root,text="",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.roll.place(x=100,y=220,width=150,height=40)
        self.name=Label(self.root,text="",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.name.place(x=250,y=220,width=150,height=40)
        self.course=Label(self.root,text=" ",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.course.place(x=400,y=220,width=150,height=40)
        self.marks=Label(self.root,text="",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.marks.place(x=550,y=220,width=160,height=40)
        self.full=Label(self.root,text="",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.full.place(x=710,y=220,width=150,height=40)
        self.per=Label(self.root,text="",font=("Times New Roman",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.per.place(x=860,y=220,width=150,height=40)

  #=======Button delete=====
        btn_delete=Button(self.root,text='Delete',font=("Times New Roman",15,"bold"),bg="red",fg="white",cursor="hand2",command=self.delete).place(x=480,y=300,width=120,height=28)


#==============================================
    def search(self):
        con = sqlite3.connect(database="rms.db")
        cur = con.cursor()
        try:
           if self.var_search.get()=="":
                messagebox.showerror("Error","Roll No. should be required ",parent=self.root)
           else:
                cur.execute("SELECT * FROM result WHERE roll =?",(self.var_search.get(),))
                row = cur.fetchone()
                print(row)
                if row!=None:
                    self.var_id=row[0]
                    self.roll.config(text=row[1])
                    self.name.config(text=row[2])
                    self.course.config(text=row[3])
                    self.marks.config(text=row[4])
                    self.full.config(text=row[5])
                    self.per.config(text=row[6])
                    
                    
                else:
                    messagebox.showerror("Error","No Record Found",parent=self.root)
                
        except Exception as ex:
           messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
    


    def clear(self):
        self.car_id=""
        self.roll.config(text="")
        self.name.config(text="")
        self.course.config(text="")
        self.marks.config(text="")
        self.full.config(text="")
        self.per.config(text="")

    

    def delete(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor() 
        try:
           if self.var_id == "":
            messagebox.showerror("Error", "Search Student result first", parent=self.root)
           else:
               cur.execute("SELECT * FROM result WHERE rid = ?", (self.var_id,))
               row = cur.fetchone()
               if row==None:
                    messagebox.showerror("Error","Invalid Student Result", parent=self.root)
               else:
                    op=messagebox.askyesno("Confirm", "Do you want to delete?", parent=self.root)
                    if op==True:
                        cur.execute("DELETE FROM result WHERE rid = ?", (self.var_id,))
                        con.commit()
                        messagebox.showinfo("Delete", "Result Deleted Successfully", parent=self.root)
                        self.clear()
                        
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        

if __name__=="__main__":
    root=Tk()
    obj=reportClass(root)
    root.mainloop()