from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox as msb


## EVENT HANDLERS ##
def cbb_books_clicked(event):
    pos = cbb_books.current()   # lấy index của item được chọn
    price = book_prices[pos]    # map sang giá của sách
    price_var.set(str(price))   # gán price_var => update sang txt_price widget

def btn_submit_clicked():
    try:
        price = int(txt_price.get())
        quantity = int(txt_quantity.get())
        if price <= 0 or quantity <= 0:
            msb.showerror('Error', 'Price and quantity must be positive!')
            return
    except ValueError:
        msb.showerror('Error', 'Price and quantity must be numbers!')
        return

    total = price * quantity
    if wrap_var.get() == True:
        total += 1.5 * quantity
    if card_var.get() == True:
        total += 1.0 * quantity
    book = cbb_books.get()
    msb.showinfo(f'Receipt for {book}', f'Book: {book} x {quantity}\nPayment: ${total}')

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
cbb_books.bind('<<ComboboxSelected>>', cbb_books_clicked)


lbl_price = Label(window, text='Price')
lbl_price.grid(row=1, column=0, padx=5, pady=5, sticky=E)

price_var = StringVar()
price_var.set('15')
txt_price = Entry(window, width=10, textvariable=price_var)
txt_price.grid(row=1, column=1, padx=5, pady=5, sticky=W)


lbl_quantity = Label(window, text='Quantity')
lbl_quantity.grid(row=2, column=0, padx=5, pady=5, sticky=E)

quantity_var = StringVar()
quantity_var.set('1')
txt_quantity = Entry(window, width=10, textvariable=quantity_var)
txt_quantity.grid(row=2, column=1, padx=5, pady=5, sticky=W)

lbl_extras = Label(window, text='Extras')
lbl_extras.grid(row=3, column=0, padx=5, pady=5, sticky=E)

wrap_var = BooleanVar()
wrap_var.set(False)
cb_wrap = Checkbutton(window, text='Wrap ($1.5)', variable=wrap_var)
cb_wrap.grid(row=3, column=1, padx=5, pady=5, sticky=W)

card_var = BooleanVar()
card_var.set(False)
cb_card = Checkbutton(window, text='Card ($1.0)', variable=card_var)
cb_card.grid(row=4, column=1, padx=5, pady=5, sticky=W)

btn_submit = Button(window, text='Submit', command=btn_submit_clicked)
btn_submit.grid(row=5, column=1, padx=5, pady=5, sticky=W)
## MAIN PROGRAM ##
window.mainloop()