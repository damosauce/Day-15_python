import tkinter as tk

window=tk.Tk()
window.title("Tkinter Grid Layout Example")
window.geometry('300x300')

for i in range(6):
    for j in range(4):
        frame=tk.Frame(master=window, relief=tk.RAISED, borderwidth=2)
        frame.grid(row=i, column=j, padx=5, pady=5)
        label=tk.Label(master=frame, text=f"Row {i}\nColumn {j}")
        label.pack()

window.mainloop()