import tkinter as tk
from tkinter.ttk import *
from Mail import *
import datetime

root = tk.Tk()

#creates blank window
root.title("Outlook Sim")
root['bg'] = 'gray85'
root.geometry('1000x700')
root.state('zoomed')

#========================
#	Title
#========================

lblTitle = tk.Label(
    root,
    text="OutlookSim",
    foreground="grey6",
    background="grey85",
    width=10,
    height=2
)
#Title Position
lblTitle.grid(column=0,row=0,sticky="n")

#========================
#	AddMailFrame
#========================
frame = tk.Frame(
    root,
    relief=tk.GROOVE,
    borderwidth=2,
    bg="grey99")

def closeAddMail():
    frame.grid_forget()

def sendMail():
    frm = "sam.hawke04@gmail.com"
    to = entTo.get()
    date = datetime.datetime.now()
    subject = entSubject.get()
    tag="tag1"
    body = txbxBody.get("1.0",'end-1c')

    Mail2Send = Mail(len(listNewMail),frm,to,date,subject,tag,body,False,False)
    AddMail(Mail2Send)

    #X      btn
btnCloseAddMail = tk.Button(
    frame,
    text="X",
    width=1,
    height=1,
    command=closeAddMail)

    #Send   btn
btnSendMail = tk.Button(
    frame,
    text="Send",
    width=5,
    height=2,
    command=sendMail)
    
    #To     lbl & entry box
lblTo = tk.Label(
    frame,
    text="To:",
    fg="grey80",
    bg="grey99")
entTo = tk.Entry(
    frame,
    width=50)
    #subject lbl & entry box
lblSubject = tk.Label(
    frame,
    text="Subject: ",
    fg="grey80",
    bg="grey99")
entSubject = tk.Entry(
    frame,
    width=50)

    #Body textbox
txbxBody = tk.Text(
    frame,
    width=50,
    height=20)

def evntAddMail():
    #make it appear
    frame.grid(column=1,row=1,padx=20,pady=20,sticky="nw")
    frame.tkraise()
    
    
    #position
    lblTo.grid(column=0,row=0,pady=5,padx=5,sticky="w")
    entTo.grid(column=0,row=0,pady=5,padx=5, sticky="n")    
    lblSubject.grid(column=0,row=1,pady=5,padx=5,sticky="w")
    entSubject.grid(column=0,row=1,pady=5,padx=5, sticky="n")    
    txbxBody.grid(column=0,row=3,pady=5,padx=5)

    btnCloseAddMail.grid(column=0,row=0,pady=0,padx=5, sticky="e")
    btnSendMail.grid(column=0,row=5,pady=5,padx=5, sticky="se")

    
    


#=========================
#           Inbox
#=========================

# frame
frmInbox = tk.Frame(
    root,
    borderwidth=5,
    bg="grey99",
    width=500,
    height=1000)
frmInbox.grid_propagate(False)
frmInbox.grid(column=1,row=1,padx=10,pady=10)

#add everything in listNewMail(() to the assigned grid
#list of buttons used for mail
listNewMail = []
lblsoz = tk.Label(
    frmInbox,
    text=(str(len(listNewMail))+" Emails"))
if(len(listNewMail) > 0):
    for x in listNewMail:
        x.grid(column=0, row=listNewMail.index(x), padx=5, pady=5, sticky="nw")
else:
    lblsoz.grid(column=0,row=0,padx=5,pady=5,sticky="nw")

#=======================
#   ReadingMailFrame
#=======================
frmReading = tk.Frame(
    root,
    borderwidth=5,
    bg="grey99",
    width=1000,
    height=1000)
frmReading.grid_propagate(False)
frmReading.grid(column=2,row=1,pady=5)

lblCurrentFrom = tk.Label(
    frmReading,
    bg="grey99")
lblCurrentSubject= tk.Label(
    frmReading,
    bg="grey99")
lblCurrentSubject.config(font=("Arial",25))
msgCurrentBody= tk.Message(
    frmReading,
    bg="grey99",
    width=950)
msgCurrentBody.config(font=("Arial",25))

#========================
#       ReadMail
#========================
def evntViewMail(Mail):
    lblCurrentFrom["text"] = Mail.to_email
    lblCurrentSubject["text"] = Mail.subject
    msgCurrentBody["text"] = Mail.body

    lblCurrentFrom.grid(column=0,row=0,pady=5,padx=5,sticky="nw")
    lblCurrentSubject.grid(column=0,row=1,pady=5,padx=5,sticky="nw")
    msgCurrentBody.grid(column=0,row=2,pady=5,padx=5,sticky="nw")
               
#=========================
#       AddMailInbox
#=========================
# use when adding mail
def AddMail(Mail):
    #make a button out of from and subject and append to mail
    btnNewMail = tk.Button(
        frmInbox,
        text=Mail.to_email+" | "+Mail.subject[:25]+" | "+str(Mail.date)[:20],
        width=70,
        height=3,
        anchor="w",
        bg="grey99",
        command= lambda:evntViewMail(Mail))
    listNewMail.append(btnNewMail)
    if(len(listNewMail) > 0):
        for x in listNewMail:
            x.grid(column=0, row=listNewMail.index(x), padx=5, pady=5, sticky="nw")
        lblsoz.grid_forget()
    else:
        lblsoz.grid(column=0,row=0,padx=250,pady=250,sticky="nw")


btnAddMail = tk.Button(
    root,
    text="+ Compose",
    width=25,
    height=2,
    command=evntAddMail)
btnAddMail.grid(column=0,row=1,pady=5,padx=5,sticky="n")

root.mainloop()


