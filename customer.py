from tkinter import * 
from PIL import Image, ImageTk
from tkinter import ttk
import random
import mysql.connector
from tkinter import messagebox
class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1295x550+230+220")

        #variable
        self.var_ref=StringVar()
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))

        self.var_fname=StringVar()
        self.var_lname = StringVar()
        self.var_gender = StringVar()
        self.var_postcode = StringVar()
        self.var_mobile = StringVar()
        self.var_email = StringVar()
        self.var_nationality = StringVar()
        self.var_idproof = StringVar()
        self.var_idnumber = StringVar()
        self.var_address = StringVar()




        # Title
        lbl_title = Label(self.root, text="ADD CUSTOMER DETAILS", font=("Arial", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        # Logo
        img2 = Image.open(r"C:\Users\lisma\Desktop\HotelManagementSystem\hotel images\logohotel.png")
        img2 = img2.resize((100, 40), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        lblimg2 = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg2.place(x=5, y=2, width=100, height=40)

        # Customer Details Frame
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="CUSTOMER DETAILS", padx=2,
                                    font=("Arial", 12, "bold"))
        labelframeleft.place(x=5, y=50, width=500, height=490)  # Width set to 500

        # Labels and Entries
        # Customer Reference
        lbl_cust_ref = Label(labelframeleft, text="CUSTOMER REF:", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_cust_ref.grid(row=0, column=0, sticky=W)

        enty_ref = ttk.Entry(labelframeleft,textvariable=self.var_ref,width=29, font=("Arial", 13, "bold"),state="readonly")
        enty_ref.grid(row=0, column=1, padx=5)

        # FName
        lbl_cname = Label(labelframeleft, text="FNAME:", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_cname.grid(row=1, column=0, sticky=W)

        txt_cname = ttk.Entry(labelframeleft,textvariable=self.var_fname,width=29, font=("Arial", 13, "bold"))
        txt_cname.grid(row=1, column=1, padx=5)

        #  LName
        lbl_mname = Label(labelframeleft, text="LNAME:", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_mname.grid(row=2, column=0, sticky=W)

        txt_mname = ttk.Entry(labelframeleft, textvariable=self.var_lname,width=29, font=("Arial", 13, "bold"))
        txt_mname.grid(row=2, column=1, padx=5)

        # Gender
        c_gender = Label(labelframeleft, text="GENDER:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_gender.grid(row=3, column=0, sticky=W)

        combo_gender = ttk.Combobox(labelframeleft, textvariable=self.var_gender,font=("Arial", 12, "bold"), width=27, state="readonly")
        combo_gender["value"] = ("Male", "Female", "Other")
        combo_gender.current(0)
        combo_gender.grid(row=3, column=1, padx=5)

        # Postcode
        c_post = Label(labelframeleft, text="POSTCODE:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_post.grid(row=4, column=0, sticky=W)

        txt_cpost = ttk.Entry(labelframeleft,textvariable=self.var_postcode, width=29, font=("Arial", 13, "bold"))
        txt_cpost.grid(row=4, column=1, padx=5)

        # Mobile Number
        c_mob = Label(labelframeleft, text="MOBILE NO.:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_mob.grid(row=5, column=0, sticky=W)

        txt_cmob = ttk.Entry(labelframeleft, textvariable=self.var_mobile,width=29, font=("Arial", 13, "bold"))
        txt_cmob.grid(row=5, column=1, padx=5)

        # Email
        c_mail = Label(labelframeleft, text="EMAIL:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_mail.grid(row=6, column=0, sticky=W)

        txt_cmail = ttk.Entry(labelframeleft, textvariable=self.var_email,width=29, font=("Arial", 13, "bold"))
        txt_cmail.grid(row=6, column=1, padx=5)

        # Nationality
        c_nat = Label(labelframeleft, text="NATIONALITY:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_nat.grid(row=7, column=0, sticky=W)

        combo_nationality = ttk.Combobox(labelframeleft, textvariable=self.var_nationality,font=("Arial", 12, "bold"), width=27, state="readonly")
        combo_nationality["value"] = ("Indian", "American", "British", "Canadian", "Australian", "Other")
        combo_nationality.current(0)
        combo_nationality.grid(row=7, column=1, padx=5)

        # ID Proof
        c_idproof = Label(labelframeleft, text="ID PROOF TYPE:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_idproof.grid(row=8, column=0, sticky=W)

        combo_id = ttk.Combobox(labelframeleft,textvariable=self.var_idproof, font=("Arial", 12, "bold"), width=27, state="readonly")
        combo_id["value"] = ("Aadhar Card", "License", "Passport")
        combo_id.current(0)
        combo_id.grid(row=8, column=1, padx=5)

        # ID Number
        c_idno = Label(labelframeleft, text="ID NUMBER:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_idno.grid(row=9, column=0, sticky=W)

        txt_cidno = ttk.Entry(labelframeleft, textvariable=self.var_idnumber,width=29, font=("Arial", 13, "bold"))
        txt_cidno.grid(row=9, column=1, padx=5)

        # Address
        c_add = Label(labelframeleft, text="ADDRESS:", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_add.grid(row=10, column=0, sticky=W)

        txt_cadd = ttk.Entry(labelframeleft, textvariable=self.var_address,width=29, font=("Arial", 13, "bold"))
        txt_cadd.grid(row=10, column=1, padx=5)

        # Buttons
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=400, width=480, height=40)  # Increased width

        btn_add = Button(btn_frame, text="ADD",command=self.add_data, font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_add.grid(row=0, column=0, padx=1)
        
        btn_upd = Button(btn_frame, text="UPDATE",command=self.update, font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_upd.grid(row=0, column=1, padx=1)
        
        btn_del = Button(btn_frame, text="DELETE",command=self.mdelete, font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_del.grid(row=0, column=2, padx=1)

        btn_reset = Button(btn_frame, text="RESET",command=self.reset,font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_reset.grid(row=0, column=3, padx=1)

        # Table Frame
        table_frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="VIEW DETAILS AND SEARCH", padx=2,
                                 font=("Arial", 12, "bold"))
        table_frame.place(x=550, y=50, width=720, height=490)  # Increased width

        c_searchby = Label(table_frame, text="SEARCH BY:", font=("Arial", 12, "bold"), bg="red",fg="white")
        c_searchby.grid(row=0, column=0, sticky=W, padx=2)
        
        self.search_var=StringVar()
        combo_search = ttk.Combobox(table_frame,textvariable=self.search_var, font=("Arial", 12, "bold"), width=15, state="readonly")
        combo_search["value"] = ("Mobile", "Ref no.")
        combo_search.current(0)
        combo_search.grid(row=0, column=1, padx=2)

        self.txtsearch=StringVar()
        txt_search = ttk.Entry(table_frame,textvariable=self.txtsearch, width=20, font=("Arial", 13, "bold"))
        txt_search.grid(row=0, column=2, padx=2)

        btn_search = Button(table_frame, text="SEARCH",command=self.search, font=("Arial", 13, "bold"), bg="black", fg="gold", width=10)
        btn_search.grid(row=0, column=3, padx=1)
        
        btn_showall = Button(table_frame, text="SHOW ALL",command=self.fetch_data, font=("Arial", 13, "bold"), bg="black", fg="gold", width=10)
        btn_showall.grid(row=0, column=4, padx=1)
        #show data table
        details_table = Frame(table_frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=860, height=350)  # Increased width

        details_table = Frame(table_frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=700, height=350)

        # Add horizontal and vertical scrollbars
        scroll_x = Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = Scrollbar(details_table, orient=VERTICAL)

        # Create the Treeview with scrollbars for customer details
        self.Cust_Details_Table = ttk.Treeview(details_table, 
                                               columns=("Ref", "FName", "LName", "Gender", "Postcode", "Mobile No.",
                                                        "Email", "Nationality", "ID Proof", "ID Number", "Address"), 
                                               xscrollcommand=scroll_x.set, 
                                               yscrollcommand=scroll_y.set)

        # Pack the scrollbars in the details_table frame
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        # Configure the scrollbars to work with the Treeview
        scroll_x.config(command=self.Cust_Details_Table.xview)
        scroll_y.config(command=self.Cust_Details_Table.yview)

        self.Cust_Details_Table.heading("Ref", text="Customer Ref")
        self.Cust_Details_Table.heading("FName", text="First Name")
        self.Cust_Details_Table.heading("LName", text="Last Name")
        self.Cust_Details_Table.heading("Gender", text="Gender")
        self.Cust_Details_Table.heading("Postcode", text="Postcode")
        self.Cust_Details_Table.heading("Mobile No.", text="Mobile No.")
        self.Cust_Details_Table.heading("Email", text="Email")
        self.Cust_Details_Table.heading("Nationality", text="Nationality")
        self.Cust_Details_Table.heading("ID Proof", text="ID Proof")
        self.Cust_Details_Table.heading("ID Number", text="ID Number")
        self.Cust_Details_Table.heading("Address", text="Address")

        self.Cust_Details_Table["show"]="headings"

        self.Cust_Details_Table.column("Ref", width=100)
        self.Cust_Details_Table.column("FName", width=100)
        self.Cust_Details_Table.column("LName", width=100)
        self.Cust_Details_Table.column("Gender", width=70)
        self.Cust_Details_Table.column("Postcode", width=100)
        self.Cust_Details_Table.column("Mobile No.", width=100)
        self.Cust_Details_Table.column("Email", width=150)
        self.Cust_Details_Table.column("Nationality", width=100)
        self.Cust_Details_Table.column("ID Proof", width=100)
        self.Cust_Details_Table.column("ID Number", width=100)
        self.Cust_Details_Table.column("Address", width=200)
        
        self.Cust_Details_Table.pack(fill=BOTH,expand=1)
        self.Cust_Details_Table.bind("<ButtonRelease-1>",self.get_cursor)
        
        self.fetch_data()

    def add_data(self):
        if self.var_mobile.get()=="" or self.var_idnumber.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try: 
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into customer values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                    self.var_ref.get(),
                                                                                                    self.var_fname.get(),
                                                                                                    self.var_lname.get(),self.var_gender.get(),
                                                                                                    self.var_postcode.get(),self.var_mobile.get(),
                                                                                                    self.var_email.get(),self.var_nationality.get(),
                                                                                                    self.var_idproof.get(),self.var_idnumber.get(),
                                                                                                    self.var_address.get() 
                                                                                                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Customer has been added",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)

    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from customer")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
            for i in rows:
                self.Cust_Details_Table.insert("",END,values=i)
        conn.commit()
        conn.close()       

    def get_cursor(self,event=""):
        cursor_row=self.Cust_Details_Table.focus()
        content=self.Cust_Details_Table.item(cursor_row)
        row=content["values"]

        self.var_ref.set(row[0]),
        self.var_fname.set(row[1]),
        self.var_postcode.set(row[4]),
        self.var_gender.set(row[3]),
        self.var_lname.set(row[2]),
        self.var_mobile.set(row[5]),
        self.var_email.set(row[6]),
        self.var_nationality.set(row[7]),
        self.var_idproof.set(row[8]),
        self.var_idnumber.set(row[9]),
        self.var_address.set(row[10])

    def update(self):
        if self.var_ref.get() == "":
            messagebox.showerror("Error", "Please select a customer to update.", parent=self.root)
            return

        if self.var_mobile.get() == "":
            messagebox.showerror("Error", "Please enter mobile no.", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="@thelis4525:)", database="management")
            my_cursor = conn.cursor()
            my_cursor.execute("UPDATE customer SET FName=%s, LName=%s, Gender=%s, Postcode=%s, Mobile=%s, Email=%s, Nationality=%s, IDProof=%s, IDNumber=%s, Address=%s WHERE Ref=%s", (
                self.var_fname.get(),
                self.var_lname.get(),
                self.var_gender.get(),
                self.var_postcode.get(),
                self.var_mobile.get(),
                self.var_email.get(),
                self.var_nationality.get(),
                self.var_idproof.get(),
                self.var_idnumber.get(),
                self.var_address.get(),
                self.var_ref.get() 
            ))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Update", "Customer details have been updated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"An error occurred: {str(es)}", parent=self.root)
        finally:
            conn.close()

    def mdelete(self):
        mdelete=messagebox.askyesno("Hotel Management System","Do you want to delete this customer",parent=self.root)
        if mdelete>0:
            conn = mysql.connector.connect(host="localhost", username="root", password="@thelis4525:)", database="management")
            my_cursor = conn.cursor()
            query="delete from customer where Ref=%s"
            value=(self.var_ref.get(),)
            my_cursor.execute(query,value)
        else:
            if not mdelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()

    def reset(self):
        #self.var_ref.set(""),
        self.var_fname.set(""),
        self.var_postcode.set(""),
        #self.var_gender.set(""),
        self.var_lname.set(""),
        self.var_mobile.set(""),
        self.var_email.set(""),
        #self.var_nationality.set(""),
        #self.var_idproof.set(""),
        self.var_idnumber.set(""),
        self.var_address.set("")
        
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))

    def search(self):
        search_by = self.search_var.get()  # Get the selected search criteria
        search_text = self.txtsearch.get()  # Get the text to search for

        # Validate the search input
        if search_text == "":
            messagebox.showwarning("Input Error", "Please enter a value to search.", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="@thelis4525:)", database="management")
            my_cursor = conn.cursor()

            # Adjusting the query based on the search criteria
            if search_by == "Mobile":
                query = "SELECT * FROM customer WHERE Mobile LIKE %s"
            else:  # Assuming the other option is "Ref no."
                query = "SELECT * FROM customer WHERE Ref LIKE %s"

            value = (f"%{search_text}%",)  # Use LIKE clause for partial matches
            my_cursor.execute(query, value)
            rows = my_cursor.fetchall()

            if len(rows) != 0:
                self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
                for i in rows:
                    self.Cust_Details_Table.insert("", END, values=i)
            else:
                messagebox.showinfo("No Results", "No customer found matching the search criteria.", parent=self.root)
                
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {str(err)}", parent=self.root)
        finally:
            conn.close()


        


if __name__ == "__main__":
    root = Tk()
    obj = Cust_Win(root)
    root.mainloop()
