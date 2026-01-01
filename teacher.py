from tkinter import *
import mysql.connector
from tkinter import messagebox
import tkinter.messagebox

# Teacher-related functions
def teacher_HOME():
    id1 = t1.get()
    p1 = t2.get()
    print("current teacher:", id1, p1)
    # ...existing code for teacher_HOME...

def blueprint2():
    bp_rec = []
    # ...existing code for blueprint2...

def insert():
    global curr_ques_no1
    conn = mysql.connector.connect(host="localhost", user="root",
                                   password="tiger", database="system5")
    cur = conn.cursor()
    a1 = QT1.get()
    a2 = QT2.get()
    print(a1, a2)
    query = "insert into computer values({}, '{}', {})".format(
        curr_ques_no1, str(a2), int(a1))
    print(query)
    cur.execute(query)
    cur.execute("commit")
    conn.close()
    tkinter.messagebox.showinfo("INSERTION DONE", "SELECT THE NEXT QUESTION")

# ...other teacher-related functions...
