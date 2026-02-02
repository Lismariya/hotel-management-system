from tkinter import * 
from PIL import Image, ImageTk
from tkinter import ttk
import random
from time import strftime
from datetime import datetime 
import mysql.connector
from tkinter import messagebox

class DetailsRoom:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1295x550+230+220")


 #Title
        lbl_title = Label(self.root, text="ROOM DETAILS", font=("Arial", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        # Logo
        img2 = Image.open(r"C:\Users\lisma\Desktop\HotelManagementSystem\hotel images\logohotel.png")
        img2 = img2.resize((100, 40), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg2.place(x=5, y=2, width=100, height=40)

        #Label
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="ADD NEW ROOM", padx=2,
                                    font=("Arial", 12, "bold"))
        labelframeleft.place(x=5, y=50, width=540, height=350)  # Width set to 500


    # Floor
        lbl_enty_floor = Label(labelframeleft, text="FLOOR", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_enty_floor.grid(row=0, column=0, sticky=W)

        self.var_floor=StringVar()
        enty_floor = ttk.Entry(labelframeleft, width=22, textvariable=self.var_floor,font=("Arial", 13, "bold"))
        enty_floor.grid(row=0, column=1, sticky=W)

        # Room No
        lbl_enty_room_no = Label(labelframeleft, text="ROOM NO", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_enty_room_no.grid(row=1, column=0, sticky=W)

        self.var_room_num=StringVar()
        enty_room_no = ttk.Entry(labelframeleft,textvariable=self.var_room_num, width=22, font=("Arial", 13, "bold"))
        enty_room_no.grid(row=1, column=1, sticky=W)

        # Room Type
        lbl_enty_room_type = Label(labelframeleft, text="ROOM TYPE", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_enty_room_type.grid(row=2, column=0, sticky=W)

        # Room Type Dropdown
        self.var_room_type = StringVar()
        combo_room_type = ttk.Combobox(labelframeleft, textvariable=self.var_room_type,font=("Arial", 13, "bold"),width=20 ,state='readonly')
        combo_room_type['values'] = ("Single", "Double", "Suite", "Deluxe", "Family")  # Add more room types as needed
        combo_room_type.grid(row=2, column=1, sticky=W)
        combo_room_type.current(0)  # Set default selection

        # Buttons
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=200, width=480, height=40)  # Increased width

        btn_add = Button(btn_frame, text="ADD",command=self.add_data, font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_add.grid(row=0, column=0, padx=1)
        
        btn_upd = Button(btn_frame, text="UPDATE", command=self.update,font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_upd.grid(row=0, column=1, padx=1)
        
        btn_del = Button(btn_frame, text="DELETE",font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_del.grid(row=0, column=2, padx=1)

        btn_reset = Button(btn_frame, text="RESET",font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_reset.grid(row=0, column=3, padx=1)

        table_frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="SHOW ROOM DETAILS", padx=2,
                                 font=("Arial", 12, "bold"))
        table_frame.place(x=600, y=55, width=600, height=346)  # Increased width


        scroll_x =ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y =ttk.Scrollbar(table_frame, orient=VERTICAL)

        # Create the Treeview with scrollbars for customer details
        self.room_table = ttk.Treeview(table_frame,columns=("floor", "Roomno", "Roomtype"
                                                                        ),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set
                                               )

        # Pack the scrollbars in the details_table frame
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        # Configure the scrollbars to work with the Treeview
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)
        self.room_table.config(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
         # Set the headings for the room_table
        self.room_table.heading("floor", text="Floor")
        self.room_table.heading("Roomno", text="Room No")
        self.room_table.heading("Roomtype", text="Room Type")

        # Show only the headings
        self.room_table["show"] = "headings"

        # Set column widths for the room_table
        self.room_table.column("floor", width=100)
        self.room_table.column("Roomno", width=120)
        self.room_table.column("Roomtype", width=120)

        self.room_table.pack(fill=BOTH,expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
    def add_data(self):
        if self.var_floor.get()=="" or self.var_room_type.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try: 
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into details values(%s,%s,%s)",(
                                                                                        self.var_floor.get(),
                                                                                        self.var_room_num.get(),
                                                                                        self.var_room_type.get(), 
                                                                                        ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","New Room added successfully",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
    
    def fetch_data(self):
            conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("select * from details")
            rows=my_cursor.fetchall()
            if len(rows)!=0:
                self.room_table.delete(*self.room_table.get_children())
                for i in rows:
                    self.room_table.insert("",END,values=i)
            conn.commit()
            conn.close() 

    def get_cursor(self,event=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]

        self.var_floor.set(row[0]),
        self.var_room_num.set(row[1]),
        self.var_room_type.set(row[2])

    def update(self):

        if self.var_floor.get() == "":
            messagebox.showerror("Error", "Please enter room no.", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="@thelis4525:)", database="management")
            my_cursor = conn.cursor()
            my_cursor.execute("UPDATE details SET  floor=%s, Roomtype=%s WHERE Roomno=%s", (
                
                self.var_floor.get(),
                self.var_room_type.get(),
                self.var_room_num.get() 
            ))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Update", "Room details have been updated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"An error occurred: {str(es)}", parent=self.root)
        finally:
            conn.close()



if __name__ == "__main__":
    root = Tk()
    obj = DetailsRoom(root)
    root.mainloop()     