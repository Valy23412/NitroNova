from tkinter import *
from tkinter import Radiobutton, messagebox, colorchooser, filedialog
from PIL import Image, ImageTk

score = 0


def press():
    global score
    score += 1
    ScoreLabel.config(text=score)


# ------------------------Help count the score----------------------------------------------

def submit():
    Username = WidgetName.get("1.0", END)
    file = "DataBase.txt"
    Actualfile = open(file, "a")
    Actualfile.write(Username)
    Actualfile.close()
    messagebox.showinfo("Saved", f"Username {Username} saved successfully!")
    if messagebox.askyesno(message = f"Hello {Username}, are you ready for the challenge?"):
        messagebox.showinfo(message="Ok, lets get started")
    else:
        Window1.destroy()


def delete():
    WidgetName.delete(0, END)


def backspace():
    WidgetName.delete(len(WidgetName.get()) - 1, END)


# -----------------------Help handle the submit, delete and backspace button--------------------------
def confidence():
    if (Confy.get()) < 3:
        messagebox.showinfo(message="Its not hard, just tap as fast as you can")
    elif (Confy.get()) < 7:
        messagebox.showinfo(message="Ok")
    else:
        messagebox.showinfo(message="Did you play this before?")


# ----------------------Create the options to play(TickBox) + confidence scale--------------------------------------------------
def List():
    X = TrackList.curselection()
    if X == (1,):
        messagebox.showinfo(message="You will be good")
    else:
        messagebox.showinfo(message="You will not be good")

def click():
    Window1.config(bg = colorchooser.askcolor()[1])
#----------------------Survey Q, Background colour-------------------------------------------
def exit():
    Window1.destroy()


Window1 = Tk()

Window1.geometry("2400x1200")
Window1.title("Count")

Window1.config(background="white")

Textcolor = Label(Window1, text="What colour do you want the background to be?",
                  font = ("Arial", 20))

Textcolor.place(x = 100, y = 700)

Button1 = Button(Window1, text="Click here", command=click,
                 bg = "blue")
Button1.place(x=700, y=700)
# -----------------------Window and icon image and color bg handled-----------------

TextQ = Label(Window1, text="How many times you can press this button in 3 seconds?",
              font=("Arial", 40, "bold"),
              fg="brown",
              bg="yellow",
              relief=RAISED,
              bd=20,
              padx=20,
              pady=20,
              compound=CENTER)

TextQ.place(x=300, y=0)

BigB = Button(Window1, text="Press this button")

BigB.config(command=press,
            font=("Arial", 40, "bold"),
            fg="black",
            bg="turquoise",
            relief=RAISED,
            bd=50,
            padx=20,
            pady=20,
            activebackground="purple",
            activeforeground="blue")

BigB.place(x=1300, y=200)

# ---------------- Text and label for the button-----

ScoreLabel = Label(Window1, text=score)
ScoreLabel.config(font=("Arial", 60, "bold"))
ScoreLabel.place(x=1600, y=600)

WidgetName = Text(Window1)
WidgetName.config(font=("Ink Free", 60, "bold"),
                  fg="blue",
                  bg="yellow",
                  bd=20,
                  width=15,
                  height = 2,)
# show = '*'

WidgetName.place(x=200, y=150)


SubmitButton = Button(Window1, text="Submit")

SubmitButton.config(command=submit,
                    font=("Times New Roman", 20),
                    fg="red",
                    bg="orange")

SubmitButton.place(x=200, y=400)

# ------Score, box for name, and the submit button-------

DeleteButton = Button(Window1, text="Delete")

DeleteButton.config(command=delete,
                    font=("Times New Roman", 20),
                    fg="red",
                    bg="brown")

DeleteButton.place(x=400, y=400)

BackSpace = Button(Window1, text="<--")

BackSpace.config(command=backspace,
                 font=("Times New Roman", 20),
                 fg="blue",
                 bg="white")

BackSpace.place(x=600, y=400)

# -------Delete & Back space button----------------------
Confy = Scale(Window1,
              from_=0,
              to=10,
              length=600,
              orient=HORIZONTAL,
              tickinterval=1,
              resolution=1,
              troughcolor="light blue",
              fg="yellow",
              bg="dark blue",
              font=("Times New Roman", 40))

Confy.set(0)
Confy.place(x=200, y=800)

ConfidenceButton = Button(Window1, text="Submit",
                          command=confidence)
ConfidenceButton.place(x=200, y=900)
# ------------Confident Scale + its button, listboxes-------------------------------------------------
TrackList = Listbox(Window1,
                    bg="green",
                    font=("Constantia", 15),
                    width=30)

TrackList.place(x=1000, y=800)
TrackList.config(height=TrackList.size())

TrackList.insert(1, "Self-employed")
TrackList.insert(3, "Student")
TrackList.insert(2, "Employed")

ListButton = Button(Window1, text="Submit", command=List)
ListButton.place(x=1000, y=900)
#------------Survey Q, and its submit button

menubar = Menu(Window1)
Window1.config(menu=menubar)

Setting = Menu(menubar, tearoff=0)

menubar.add_cascade(label="Settings", menu=Setting)
Setting.add_command(label="Exit", command=exit)
Setting.add_separator()
Setting.add_command(label="Undo")
Setting.add_separator()
Setting.add_command(label="Redo")
Setting.add_separator()
Setting.add_command(label="Restart")

Edit = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=Edit)
Edit.add_command(label="Change background colour",command=click)
Edit.add_separator()

#--------------Menubar created---------------------
Window1.mainloop()