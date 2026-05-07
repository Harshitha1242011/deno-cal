from tkinter import *

from tkinter import messagebox

root=Tk()
root.title("denomination counter")
root.configure(bg="lightblue")
root.geometry("650x400")



label=Label(root,bg="lightblue")
label.place(x=180,y=20)

label1=Label(
    root,
    text="hey user! welcome to denomination counter application.",bg="light blue"
)
label1.place(relx=0.5,y=340,anchor=CENTER)

def msg():
    MsgBox=messagebox.showinfo(
        "Alert",
        "do you want to calculate the denomination count?"
    )
    if msg=="ok":
        topwin()
button1=Button(
    root,
    text="lets get started!",
    command=msg,
    bg="brown",
    fg="white",
    
)
button1.place(x=260,y=360)

def topwin():
    top=Toplevel()
    top.title("denomination counter")
    top.configure(bg="lightgrey")
    top.geometry("600x350+50+50")
    label=label(top,text="enter the amount to calculate the denomination count",bg="lightgrey")
    entry=Entry(top)
    lbl=Label(
        top,
        text="here are number of notes for each denomination",bg="lightgrey"
    )
    l1=Label(top,text="2000",bg="lightgrey")
    l2=Label(top,text="500",bg="lightgrey")
    l3=Label(top,text="100",bg="lightgrey")
    
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    
    def calculator():
        try:
            amount=int(entry.get())
            note2000=amount//2000
            amount%=2000
            
            note500=amount//500
            amount%=500
            
            note100=amount//100
            
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            
            t1.insert(0,str(note2000))
            t2.insert(0,str(note500))
            t3.insert(0,str(note100))
        except ValueError:
            messagebox.showerror( "error","Invalid Input", "Please enter a valid amount.")
    btn=Button(
        top,
        text="calculate",command=calculator,bg="blue",fg="white")
    
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)

    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

# -------------------------------
# Start Main Loop
# -------------------------------
root.mainloop()
    