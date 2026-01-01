from tkinter import *
import mysql.connector
from teacher import teacher_HOME
from student import STUDENT_HOME

# Main application logic
w = Tk()
w.geometry("500x400")
w.title("Home page")

l1 = Label(w, text="BVM SCHOOLS", font=("COOPER BLACK", 16), fg="#766a31", height=2, width=35, bg="light green")
l1.place(x=0, y=2)

l2 = Label(w, text="LOGIN", font=("COOPER BLACK", 10), width=20, bg="light blue")
l2.place(x=165, y=180)

# Fetching email and password from database
conn = mysql.connector.connect(host="localhost", user="root", password="tiger", database="system5")
cur = conn.cursor()
cur.execute("Select email,password from student_list")
x1 = cur.fetchall()
cur.execute("Select email,password from teacher")
x2 = cur.fetchall()

l3 = Label(w, text="EMAIL", font=("COOPER BLACK", 10, "italic"), width=10, bg="light green")
l3.place(x=20, y=220)
t1 = Entry(w, width=35)
t1.place(x=250, y=220)

l4 = Label(w, text="PASSWORD", font=("COOPER BLACK", 10, "italic"), width=10, bg="light green")
l4.place(x=20, y=250)
t2 = Entry(w, width=35, show="*")
t2.place(x=250, y=250)

MASTER_LABEL = Label(w, text="SELECT USER DESIGNATION", font=("COOPER BLACK", 10), bg="LIGHT BLUE", width=30)
MASTER_LABEL.place(x=120, y=300)

v = IntVar()
R1 = Radiobutton(w, text="STUDENT", bg="orange", width=10, cursor="dot", variable=v, command=STUDENT_HOME, relief="raised")
R2 = Radiobutton(w, text="TEACHER", bg="orange", width=10, cursor="dot", variable=v, command=teacher_HOME, relief="raised")
R1.place(x=20, y=330)
R2.place(x=20, y=360)

w.mainloop()