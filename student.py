from tkinter import *
import mysql.connector
from tkinter import messagebox

# Student-related functions
def STUDENT_HOME():
    id1 = t1.get()
    p2 = t2.get()
    print("current user:", id1, p2)
    conn = mysql.connector.connect(host="localhost", user="root",
                                   password="tiger", database="system5")
    cur = conn.cursor()
    query = "select * from student_list where email = '{}'".format(id1)
    cur.execute(query)
    global info
    info = cur.fetchone()

# ...other student-related functions...

def report():
    id1 = t1.get()
    f1.place(x=30, y=300)
    f3.place(x=20, y=120)
    conn = mysql.connector.connect(host="localhost", user="root",
                                   password="tiger", database="system5")
    cur = conn.cursor()
    # ...existing code for report...

# ...other student-related functions...
