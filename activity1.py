from tkinter import *

window=Tk()
window.title("Tkinter simple window")
window.geometry('300x300')

Greeting=Label(text="Hello, user!", fg="black",bg="white")
button=Button(text="Click Me", bg="black", fg="white")
entry=Entry(fg="yellow", bg="blue", width=50)
Greeting.pack()
button.pack()
entry.pack()

frame=Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label=Label(master=frame, text="Simple frame")
label.pack()

textbox=Text(fg="green", bg="yellow")
textbox.pack()
window.mainloop()