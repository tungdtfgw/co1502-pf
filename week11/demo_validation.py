from tkinter import *
from tkinter import messagebox as msb
## EVENT HANDLERS ##
def btn_submit_clicked():
    # validate inputs
    name = txt_name.get()
    age = int(txt_age.get())
    if name == '':
        msb.showerror('Error', 'Name cannot be empty!')
        return

    if age < 0 or age > 120:
        msb.showerror('Error', 'Age must be in range [0, 120]')
        return

    msb.showinfo('Info', 'All inputs are validated')

## CREATE WINDOW ##
window = Tk()
window.title('Demo Validation')
window.geometry('300x250')

## CREATE WIDGETS ##
lbl_name = Label(window, text='Name:')
lbl_name.grid(row=0, column=0, padx=5, pady=5, sticky=E)

txt_name = Entry(window, width=10)
txt_name.grid(row=0, column=1, padx=5, pady=5, sticky=W)

lbl_age = Label(window, text='Age:')
lbl_age.grid(row=1, column=0, padx=5, pady=5, sticky=E)

txt_age = Entry(window, width=10)
txt_age.grid(row=1, column=1, padx=5, pady=5, sticky=W)

btn_submit = Button(window, text='Submit', command=btn_submit_clicked)
btn_submit.grid(row=2, column=1, padx=5, pady=5, sticky=W)

## MAIN PROGRAM ##
window.mainloop()