import mysql.connector as bot

record_of_students={

    1001 : {
        'NAME':'Aahana Srivastava',
        'EMAIL ID':'aahana2801@gmail.com',
        'TOTAL MARKS':400

    },
    1002 : {
        'NAME':'Hridya S Pillai',
        'EMAIL ID':'Hridya@gmail.com',
        'TOTAL MARKS':300

    },
    1003 : {
        'NAME':'Vaishnavi',
        'EMAIL ID':'Vaishnavi@gmail.com',
        'TOTAL MARKS':340

    },
    1004 : {
        'NAME':'Jahnavi',
        'EMAIL ID':'Jahnavi@gmail.com',
        'TOTAL MARKS':330

    }

}

def populateStudentRecords():
    global list_of_records_from_db
    #print('LOG: Connect To Database')
    mydb=bot.connect(
        host='localhost',
        user='root',
        passwd='Tiger@123',
        database='g01d18x'
    )
    my_cursor=mydb.cursor()
    query="SELECT * FROM student;"
    print('The query fired: ',query)
    my_cursor.execute(query)
    
    list_of_records_from_db=my_cursor.fetchall()



def generateTable():
    global list_of_records_from_db
    global record_of_students
    sid="STUDENT ID"
    name="STUDENT NAME"
    email="EMAIL ID"
    total_marks="TOTAL MARKS"

    output_header=f"| {sid:10} | {name:20} | {email:20} | {total_marks:12} |"
    outputmsg="\n"
    outputmsg=outputmsg+("-"*75)+"\n"
    outputmsg=outputmsg+output_header+"\n"
    outputmsg=outputmsg+("-"*75)+"\n"

    populateStudentRecords()
    #print(list_of_records_from_db)

    for record in list_of_records_from_db:
        sid=record[0]
        name=record[1]
        email=record[2]
        total_marks=record[3]
        output_row=f"| {sid:^10} | {name:20} | {email:20} | {total_marks:^12} |"
        outputmsg=outputmsg+output_row+"\n"
    outputmsg=outputmsg+("-"*75)+"\n"
    return outputmsg
'''
    for key in record_of_students:
        sid=key
        value=record_of_students[key]

        name=value['NAME']
        email=value['EMAIL ID']
        total_marks=value['TOTAL MARKS']

        output_row=f"| {sid:^10} | {name:20} | {email:20} | {total_marks:^12} |"
        outputmsg=outputmsg+output_row+"\n"
    outputmsg=outputmsg+("-"*75)+"\n"
    return outputmsg
'''
    
def display():
    result=generateTable()
    label_data.configure(text=result)
key=1000
def prev():
    global key
    key=key-1
    if(key<1001):
        outputmsg='click >>'
        key=1000
    else:
        
        student_record=record_of_students[key]
        name=student_record['NAME']
        email_ID=student_record['EMAIL ID']
        total_marks=student_record['TOTAL MARKS']
        outputmsg=""
        outputmsg=outputmsg+"Student ID: "+str(key)+"\n"
        outputmsg=outputmsg+"Student name: "+name+"\n"
        outputmsg=outputmsg+"Student Email ID: "+email_ID+"\n"
        outputmsg=outputmsg+"total marks: "+str(total_marks)+"\n"
    label_data.configure(text=outputmsg)

def next():
    global key
    key=key+1
    if(key>1000+len(record_of_students)):
        outputmsg='click <<'
        key=1000+len(record_of_students)+1
    else:
        student_record=record_of_students[key]
        name=student_record['NAME']
        email_ID=student_record['EMAIL ID']
        total_marks=student_record['TOTAL MARKS']
        outputmsg=""
        outputmsg=outputmsg+"Student ID: "+str(key)+"\n"
        outputmsg=outputmsg+"Student name: "+name+"\n"
        outputmsg=outputmsg+"Student Email ID: "+email_ID+"\n"
        outputmsg=outputmsg+"total marks: "+str(total_marks)+"\n"
    label_data.configure(text=outputmsg)
    
def add_student():
    global record_of_students
    student_name=entry_name.get()
    student_email=entry_email.get()
    student_marks=float(entry_marks.get())
    nextSID=len(record_of_students)+1001
    student_record={}
    student_record['NAME']=student_name
    student_record['EMAIL ID']=student_email
    student_record['TOTAL MARKS']=student_marks
    record_of_students[nextSID]=student_record

import tkinter as tk
root=tk.Tk()
root.geometry("1000x800")
root.configure(bg="yellow")


frame1=tk.Label(root,bg="yellow")
frame2=tk.Label(root,bg="yellow")
frame3=tk.Label(root,bg="yellow")
frame4=tk.Label(root,bg="yellow")
frame5=tk.Label(root,bg="yellow")

frame1.pack(pady=10)
frame2.pack(pady=10)
frame3.pack(pady=10)
frame4.pack(pady=10)
frame5.pack(pady=10)


label1=tk.Label(frame1,text='STUDENT INFO',font=('Arial',17,'bold'),bg="yellow")



label_data=tk.Label(frame2,text='',font=('courier',16),padx=20,pady=10,bg="orange",width=80,height=10)
buttonprev=tk.Button(frame3,text="<<",command=prev,font=('Arial',20,'bold'),padx=10,pady=10)
button=tk.Button(frame3,text="ALL STUDENTS",command=display,font=('Arial',20,'bold'),padx=10,pady=10)
buttonnext=tk.Button(frame3,text=">>",command=next,font=('Arial',20,'bold'),padx=10,pady=10)

label_name=tk.Label(frame4,text='Enter Student name: ',font=('Arial',15,'normal'),bg="orange")
entry_name=tk.Entry(frame4,font=('Arial',20,'normal'))

label_email=tk.Label(frame4,text='Enter Student Email ID: ',font=('Arial',15,'normal'),bg="orange")
entry_email=tk.Entry(frame4,font=('Arial',20,'normal'))

label_marks=tk.Label(frame4,text='Enter total marks: ',font=('Arial',15,'normal'),bg="orange")
entry_marks=tk.Entry(frame4,font=('Arial',20,'normal'))

buttonadd=tk.Button(frame5,text="ADD STUDENT",command=add_student,font=('Arial',15,'bold'),padx=5,pady=5)

label1.pack()

label_data.pack()
buttonprev.pack(side=tk.LEFT,padx=10)
button.pack(side=tk.LEFT,padx=10)
buttonnext.pack(side=tk.LEFT,padx=10)
label_name.pack()
entry_name.pack()
label_email.pack()
entry_email.pack()
label_marks.pack()
entry_marks.pack()
buttonadd.pack()
root.mainloop()