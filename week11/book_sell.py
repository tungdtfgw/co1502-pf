from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox as msb


## EVENT HANDLERS ##

## CREATE WINDOW ##
window = Tk()
window.title('Book Sell')
window.geometry('300x250')

## CREATE WIDGETS ##
lbl_book = Label(window, text='Books')
lbl_book.grid(row=0, column=0, padx=5, pady=5, sticky=E)

cbb_books = Combobox(window, width=10)
cbb_books.grid(row=0, column=1, padx=5, pady=5, sticky=W)
cbb_books['values'] = ['Harry Potter', 'Quo Vadis', 'Little Prince']
book_prices = [15, 20, 10]
cbb_books.current(0)

lbl_price = Label(window, text='Price')
lbl_price.grid(row=1, column=0, padx=5, pady=5, sticky=E)

txt_price = Entry(window, width=10)
txt_price.grid(row=1, column=1, padx=5, pady=5, sticky=W)

lbl_quantity = Label(window, text='Quantity')
lbl_quantity.grid(row=2, column=0, padx=5, pady=5, sticky=E)

txt_quantity = Entry(window, width=10)
txt_quantity.grid(row=2, column=1, padx=5, pady=5, sticky=W)

lbl_extras = Label(window, text='Extras')
lbl_extras.grid(row=3, column=0, padx=5, pady=5, sticky=E)

cb_wrap = Checkbutton(window, text='Wrap ($1.5)')
cb_wrap.grid(row=3, column=1, padx=5, pady=5, sticky=W)

cb_card = Checkbutton(window, text='Card ($1.0)')
cb_card.grid(row=4, column=1, padx=5, pady=5, sticky=W)

btn_submit = Button(window, text='Submit')
btn_submit.grid(row=5, column=1, padx=5, pady=5, sticky=W)
## MAIN PROGRAM ##
window.mainloop()