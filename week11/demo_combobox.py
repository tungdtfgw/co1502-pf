from tkinter import *
from tkinter.ttk import *
## EVENT HANDLERS ##
def cbb_laptop_clicked(event):
    laptop = cbb_laptop.get()
    lbl_laptop.config(text=f'You choose {laptop}')

## CREATE WINDOW ##
window = Tk()
window.title('Demo Combobox')
window.geometry('300x250')

## CREATE WIDGETS ##
cbb_laptop = Combobox(window)
cbb_laptop['values'] = ['Macbook', 'HP', 'Lenovo', 'Toshiba']
cbb_laptop.current(0) # set Macbook as current option
cbb_laptop.grid(row=0, column=0)
cbb_laptop.bind('<<ComboboxSelected>>', cbb_laptop_clicked)

lbl_laptop = Label(window, text='You choose Macbook')
lbl_laptop.grid(row=0, column=1)

## MAIN PROGRAM ##
window.mainloop()