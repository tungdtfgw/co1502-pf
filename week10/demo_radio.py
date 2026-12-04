from tkinter import *

## EVENT HANDLERS ##
def rd_ship_clicked():
    fee = ship_var.get()
    lbl_ship.configure(text=f'Ship Fee: ${fee}')

## CREATE WINDOW ##
window = Tk()
window.title('Demo Radio Button')
window.geometry('300x250')

## CREATE WIDGETS ##
ship_var = IntVar()
ship_var.set(10)

rd_normal = Radiobutton(window, text='Normal ($10)', value=10, variable=ship_var, command=rd_ship_clicked)
rd_normal.grid(row=0, column=0, padx=5, pady=5, sticky=W)

rd_fast = Radiobutton(window, text='Fast ($15)', value=15, variable=ship_var, command=rd_ship_clicked)
rd_fast.grid(row=1, column=0, padx=5, pady=5, sticky=W)

rd_now = Radiobutton(window, text='Now ($20)', value=20, variable=ship_var, command=rd_ship_clicked)
rd_now.grid(row=2, column=0, padx=5, pady=5, sticky=W)

lbl_ship = Label(window, text='Ship Fee: $10')
lbl_ship.grid(row=3, column=0, padx=5, pady=5, sticky=W)

## MAIN PROGRAM ##
window.mainloop()