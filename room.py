from tkinter import * 
from PIL import Image, ImageTk
from tkinter import ttk
import random
from time import strftime
from datetime import datetime 
import mysql.connector
from tkinter import messagebox

class Roombooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1295x550+230+220")

        #variables
        self.var_contact = StringVar()
        self.var_check_in_date = StringVar()
        self.var_check_out_date = StringVar()
        self.var_room_type = StringVar()
        self.var_available_room = StringVar()
        self.var_no_of_days = StringVar()
        self.var_tax_paid = StringVar()
        self.var_meal = StringVar()
        self.var_subtotal = StringVar()
        self.var_total_cost = StringVar()  




        #Title
        lbl_title = Label(self.root, text="ROOM BOOKING DETAILS", font=("Arial", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        # Logo
        img2 = Image.open(r"C:\Users\lisma\Desktop\HotelManagementSystem\hotel images\logohotel.png")
        img2 = img2.resize((100, 40), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        lblimg2 = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg2.place(x=5, y=2, width=100, height=40)

        #Label
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="ROOM BOOKING", padx=2,
                                    font=("Arial", 12, "bold"))
        labelframeleft.place(x=5, y=50, width=500, height=490)  # Width set to 500

        # Labels and Entries
        # Customer Reference
        lbl_cust_contact = Label(labelframeleft, text="CUSTOMER CONTACT", font=("Arial", 12, "bold"), padx=2, pady=6)
        lbl_cust_contact.grid(row=0, column=0, sticky=W)

        enty_contact = ttk.Entry(labelframeleft,textvariable=self.var_contact,width=20, font=("Arial", 13, "bold"))
        enty_contact.grid(row=0, column=1, sticky=W)

        btn_fetch = Button(labelframeleft, command=self.Fetch_contact, text="FETCH", font=("Arial", 13, "bold"), bg="black", fg="gold", width=6)
        btn_fetch.place(x=385, y=3)



        #check in date
        check_in_date = Label(labelframeleft, text="CHECK IN DATE", font=("Arial", 12, "bold"), padx=2, pady=6)
        check_in_date.grid(row=1, column=0, sticky=W)

        txtcheck_in_date = ttk.Entry(labelframeleft,textvariable=self.var_check_in_date,width=29, font=("Arial", 13, "bold"))
        txtcheck_in_date.grid(row=1, column=1)
        #check out date
        check_out_date = Label(labelframeleft, text="CHECK OUT DATE", font=("Arial", 12, "bold"), padx=2, pady=6)
        check_out_date.grid(row=2, column=0, sticky=W)

        txtcheck_out_date = ttk.Entry(labelframeleft,textvariable=self.var_check_out_date,width=29, font=("Arial", 13, "bold"))
        txtcheck_out_date.grid(row=2, column=1, padx=5)
        #room_type
        # Label for Room Type
        c_room_type = Label(labelframeleft, text="ROOM TYPE", font=("Arial", 12, "bold"), padx=2, pady=6)
        c_room_type.grid(row=3, column=0, sticky=W)

        combo_room_type = ttk.Combobox(labelframeleft,textvariable=self.var_room_type, font=("Arial", 12, "bold"), width=27)
        combo_room_type["value"] = ("Single", "Double", "Suite", "Deluxe", "Family")
        combo_room_type.current(0)  # Default selection
        combo_room_type.grid(row=3, column=1, padx=5)
        # Available Room
        available_room = Label(labelframeleft, text="AVAILABLE ROOM", font=("Arial", 12, "bold"), padx=2, pady=6)
        available_room.grid(row=4, column=0, sticky=W)

        txtavailable_room = ttk.Entry(labelframeleft,textvariable=self.var_available_room, width=29, font=("Arial", 13, "bold"))
        txtavailable_room.grid(row=4, column=1, padx=5)
        #meal
        meal = Label(labelframeleft, text="MEAL", font=("Arial", 12, "bold"), padx=2, pady=6)
        meal.grid(row=5, column=0, sticky=W)

        txtmeal = ttk.Entry(labelframeleft,textvariable=self.var_meal, width=29, font=("Arial", 13, "bold"))
        txtmeal.grid(row=5, column=1, padx=5)
        # No Of Days
        no_of_days = Label(labelframeleft, text="NO. OF DAYS", font=("Arial", 12, "bold"), padx=2, pady=6)
        no_of_days.grid(row=6, column=0, sticky=W)

        txtno_of_days = ttk.Entry(labelframeleft,textvariable=self.var_no_of_days, width=29, font=("Arial", 13, "bold"))
        txtno_of_days.grid(row=6, column=1, padx=5)
        #Tax
        tax_paid = Label(labelframeleft, text="TAX PAID", font=("Arial", 12, "bold"), padx=2, pady=6)
        tax_paid.grid(row=7, column=0, sticky=W)

        txttax_paid = ttk.Entry(labelframeleft,textvariable=self.var_tax_paid, width=29, font=("Arial", 13, "bold"))
        txttax_paid.grid(row=7, column=1, padx=5)
        # Subtotal
        subtotal = Label(labelframeleft, text="SUBTOTAL", font=("Arial", 12, "bold"), padx=2, pady=6)
        subtotal.grid(row=8, column=0, sticky=W)

        txtsubtotal = ttk.Entry(labelframeleft,textvariable=self.var_subtotal, width=29, font=("Arial", 13, "bold"))
        txtsubtotal.grid(row=8, column=1, padx=5)

        # Total Cost
        total_cost = Label(labelframeleft, text="TOTAL COST", font=("Arial", 12, "bold"), padx=2, pady=6)
        total_cost.grid(row=9, column=0, sticky=W)

        txttotal_cost = ttk.Entry(labelframeleft, textvariable=self.var_total_cost,width=29, font=("Arial", 13, "bold"))
        txttotal_cost.grid(row=9, column=1, padx=5)

        #bill button
        btn_bill = Button(labelframeleft, text="BILL",command=self.total ,font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_bill.grid(row=10, column=0, padx=1,sticky=W)
        


        # Buttons
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=400, width=480, height=40)  # Increased width

        btn_add = Button(btn_frame, text="ADD",command=self.add_data, font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_add.grid(row=0, column=0, padx=1)
        
        btn_upd = Button(btn_frame, text="UPDATE",command=self.update, font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_upd.grid(row=0, column=1, padx=1)
        
        btn_del = Button(btn_frame, text="DELETE",command=self.mdelete,font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_del.grid(row=0, column=2, padx=1)

        btn_reset = Button(btn_frame, text="RESET",command=self.reset,font=("Arial", 13, "bold"), bg="black", fg="gold", width=11)
        btn_reset.grid(row=0, column=3, padx=1)

        #image
        img3 = Image.open(r"C:\Users\lisma\Desktop\HotelManagementSystem\hotel images\bed.jpg")
        img3 = img3.resize((480, 300), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        lblimg3 = Label(self.root, image=self.photoimg3, bd=0, relief=RIDGE)
        lblimg3.place(x=790, y=55, width=480, height=300)

               

    # Table Frame
        table_frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="VIEW DETAILS AND SEARCH", padx=2,
                                 font=("Arial", 12, "bold"))
        table_frame.place(x=550, y=280, width=720, height=260)  # Increased width

        c_searchby = Label(table_frame, text="SEARCH BY:", font=("Arial", 12, "bold"), bg="red",fg="white")
        c_searchby.grid(row=0, column=0, sticky=W, padx=2)
        
        self.search_var=StringVar()
        combo_search = ttk.Combobox(table_frame,textvariable=self.search_var, font=("Arial", 12, "bold"), width=15, state="readonly")
        combo_search["value"] = ("Contact", "Room")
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
        details_table.place(x=0, y=50, width=860, height=180)  # Increased width
        
        # Add horizontal and vertical scrollbars
        scroll_x =ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y =ttk.Scrollbar(details_table, orient=VERTICAL)

        # Create the Treeview with scrollbars for customer details
        self.room_table = ttk.Treeview(details_table,columns=("Contact", "CheckInDate", "CheckOutDate", "RoomType", 
                                                                        "AvailableRoom", "Meal", "NoOfDays", "TaxPaid", "Subtotal", "TotalCost"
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
        self.room_table.heading("Contact", text="Contact")
        self.room_table.heading("CheckInDate", text="Check-In Date")
        self.room_table.heading("CheckOutDate", text="Check-Out Date")
        self.room_table.heading("RoomType", text="Room Type")
        self.room_table.heading("AvailableRoom", text="Available Room")
        self.room_table.heading("Meal", text="Meal")
        self.room_table.heading("NoOfDays", text="No. of Days")
        self.room_table.heading("TaxPaid", text="Tax Paid")
        self.room_table.heading("Subtotal", text="Subtotal")
        self.room_table.heading("TotalCost", text="Total Cost")

        # Show only the headings
        self.room_table["show"] = "headings"

        # Set column widths for the room_table
        self.room_table.column("Contact", width=100)
        self.room_table.column("CheckInDate", width=120)
        self.room_table.column("CheckOutDate", width=120)
        self.room_table.column("RoomType", width=120)
        self.room_table.column("AvailableRoom", width=120)
        self.room_table.column("Meal", width=100)
        self.room_table.column("NoOfDays", width=100)
        self.room_table.column("TaxPaid", width=100)
        self.room_table.column("Subtotal", width=100)
        self.room_table.column("TotalCost", width=120)

        # Pack the Treeview to fill the available space
        self.room_table.pack(fill=BOTH, expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()


    
    def add_data(self):
        if self.var_contact.get()=="" or self.var_check_in_date.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try: 
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into room values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                                        self.var_contact.get(),
                                                                                        self.var_check_in_date.get(),
                                                                                        self.var_check_out_date.get(),
                                                                                        self.var_room_type.get(),
                                                                                        self.var_available_room.get(),
                                                                                        self.var_meal.get(),
                                                                                        self.var_no_of_days.get() 
                                                                                        ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Room Booked",parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning",f"Something went wrong:{str(es)}",parent=self.root)
    def fetch_data(self):
            conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
            my_cursor=conn.cursor()
            my_cursor.execute("select * from room")
            rows=my_cursor.fetchall()
            if len(rows)!=0:
                self.room_table.delete(*self.room_table.get_children())
                for i in rows:
                    self.room_table.insert("",END,values=i)
            conn.commit()
            conn.close()       
#get cursor
    def get_cursor(self,event=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]

        self.var_contact.set(row[0]),
        self.var_check_in_date.set(row[1]),
        self.var_check_out_date.set(row[2]),
        self.var_room_type.set(row[3]),
        self.var_available_room.set(row[4]),
        self.var_meal.set(row[5]),
        self.var_no_of_days.set(row[6]) 

    
    #update
    def update(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please select a customer contact to update.", parent=self.root)
            return

        if self.var_available_room.get() == "":
            messagebox.showerror("Error", "Please enter room no.", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="@thelis4525:)", database="management")
            my_cursor = conn.cursor()
            my_cursor.execute("UPDATE room SET  check_in=%s, check_out=%s, roomtype=%s, roomavailable=%s, meal=%s, noofdays=%s WHERE contact=%s", (
                
                self.var_check_in_date.get(),
                self.var_check_out_date.get(),
                self.var_room_type.get(),
                self.var_available_room.get(),
                self.var_meal.get(),
                self.var_no_of_days.get(),
                self.var_contact.get() 
            ))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Update", "Room details have been updated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"An error occurred: {str(es)}", parent=self.root)
        finally:
            conn.close()

    #delete
    def mdelete(self):
        mdelete=messagebox.askyesno("Hotel Management System","Do you want to delete this customer",parent=self.root)
        if mdelete>0:
            conn = mysql.connector.connect(host="localhost", username="root", password="@thelis4525:)", database="management")
            my_cursor = conn.cursor()
            query="delete from room where contact=%s"
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
        else:
            if not mdelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()

    #reset
    def reset(self):
        self.var_contact.set(""),
        self.var_check_in_date.set(""),
        self.var_check_out_date.set(""),
        #self.var_room_type.set(""),
        self.var_available_room.set(""),
        self.var_meal.set(""),
        self.var_no_of_days.set("")    
        self.var_tax_paid.set("")
        self.var_subtotal.set("")
        self.var_total_cost.set("")
    
    
    #All data Fetch
    def Fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","Please Enter Contact Number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
            my_cursor=conn.cursor()
            query=("select FName from customer where Mobile=%s")
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()


            if row==None:
                messagebox.showerror("Error","Invalid Contact Number",parent=self.root)
            else:
                conn.commit()
                conn.close()

                showDataFrame=Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showDataFrame.place(x=540,y=60,width=240,height=210)

                lblName=Label(showDataFrame,text="FName:",font=("arial",12,"bold"))
                lblName.place(x=0,y=0)

                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=0)

                #Lname
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                query=("select LName from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                lblLName=Label(showDataFrame,text="LName:",font=("arial",12,"bold"))
                lblLName.place(x=0,y=30)
                lb2=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lb2.place(x=90,y=30)
                #gender
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                query=("select Gender from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                lblGender = Label(showDataFrame, text="Gender:", font=("Arial", 12, "bold"))
                lblGender.place(x=0, y=60)
                lb2Gender = Label(showDataFrame, text=row, font=("Arial", 12, "bold")) 
                lb2Gender.place(x=90, y=60)

                # Display Nationality
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                query=("select Nationality from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                lblNationality = Label(showDataFrame, text="Nationality:", font=("Arial", 12, "bold"))
                lblNationality.place(x=0, y=90)
                lb2Nationality = Label(showDataFrame, text=row, font=("Arial", 12, "bold")) 
                lb2Nationality.place(x=90, y=90)

                #idproof
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                query=("select IDNumber from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                lblIDProof = Label(showDataFrame, text="IDNumber:", font=("Arial", 12, "bold"))
                lblIDProof.place(x=0, y=120)
                lb2IDProof = Label(showDataFrame, text=row, font=("Arial", 12, "bold")) 
                lb2IDProof.place(x=90, y=120)

                # Display Address
                conn=mysql.connector.connect(host="localhost",username="root",password="@thelis4525:)",database="management")
                my_cursor=conn.cursor()
                query=("select Address from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                lblAddress = Label(showDataFrame, text="Address:", font=("Arial", 12, "bold"))
                lblAddress.place(x=0, y=150)
                lb2Address = Label(showDataFrame, text=row, font=("Arial", 12, "bold")) 
                lb2Address.place(x=90, y=150)
    #search system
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
            if search_by == "Contact":
                query = "SELECT * FROM room WHERE contact LIKE %s"
            else:  # Assuming the other option is "Ref no."
                query = "SELECT * FROM room WHERE roomavailable LIKE %s"

            value = (f"%{search_text}%",)  # Use LIKE clause for partial matches
            my_cursor.execute(query, value)
            rows = my_cursor.fetchall()

            if len(rows) != 0:
                self.room_table.delete(*self.room_table.get_children())
                for i in rows:
                    self.room_table.insert("", END, values=i)
            else:
                messagebox.showinfo("No Results", "No customer found matching the search criteria.", parent=self.root)
                
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {str(err)}", parent=self.root)
        finally:
            conn.close()








    def total(self):
        inDate=self.var_check_in_date.get()
        outDate=self.var_check_out_date.get()
        inDate=datetime.strptime(inDate,"%d/%m/%Y")
        outDate=datetime.strptime(outDate,"%d/%m/%Y")
        no_of_days=abs(outDate-inDate).days
        self.var_no_of_days.set(no_of_days)

    # Pricing calculation based on meal and room type
        # Define the meal and room costs for different combinations
        meal_costs = {
        "NON-VEG": 600.0,
        "VEG": 400.0
}

        room_costs = {
        "Single": 700.0,
        "Double": 1000.0,
        "Suite": 1500.0,
        "Deluxe": 2000.0,
        "Family": 2500.0
}

# Get selected meal type and room type
        meal_type = self.var_meal.get()
        room_type = self.var_room_type.get()

# Ensure the selected types exist in the dictionary
        if meal_type in meal_costs and room_type in room_costs:
            meal_cost = meal_costs[meal_type]
            room_cost = room_costs[room_type]

    # Calculate total cost per day
            total_per_day = meal_cost + room_cost
            total_cost = no_of_days * total_per_day

    # Calculate tax (9% of total cost)
            tax = total_cost * 0.09
    # Calculate subtotal (cost before tax)
            subtotal = total_cost
    # Calculate total cost including tax
            total_with_tax = total_cost + tax

    # Format and set values for display
            self.var_tax_paid.set("Rs. " + str("%.2f" % tax))
            self.var_subtotal.set("Rs. " + str("%.2f" % subtotal))
            self.var_total_cost.set("Rs. " + str("%.2f" % total_with_tax))

        else:
    # Handle the case where an invalid selection is made
            self.var_tax_paid.set("Invalid Selection")
            self.var_subtotal.set("Invalid Selection")
            self.var_total_cost.set("Invalid Selection")

if __name__ == "__main__":
    root = Tk()
    obj = Roombooking(root)
    root.mainloop()      