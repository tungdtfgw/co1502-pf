from tkinter import *

## EVENT HANDLERS ##
def btn_ok_clicked():
    price = int(txt_price.get())
    quant = int(txt_quantity.get())

    total = price * quant
    vat = total * 0.1

    total += vat

    lbl_vat_value.configure(text=f'${vat}')
    lbl_total_value.configure(text=f'${total}')

## CREATE WINDOW ##
window = Tk()
window.title('Payment Form')
window.geometry('300x250')

## CREATE WIDGETS ##
lbl_product = Label(window, text='Product:')
lbl_product.grid(row=0, column=0, padx=5, pady=5, sticky=E)

txt_product = Entry(window, width=10)
txt_product.grid(row=0, column=1, padx=5, pady=5, sticky=W)

lbl_price = Label(window, text='Price:')
lbl_price.grid(row=1, column=0, padx=5, pady=5, sticky=E)

txt_price = Entry(window, width=10)
txt_price.grid(row=1, column=1, padx=5, pady=5, sticky=W)

lbl_quantity = Label(window, text='Quantity:')
lbl_quantity.grid(row=2, column=0, padx=5, pady=5, sticky=E)

txt_quantity = Entry(window, width=10)
txt_quantity.grid(row=2, column=1, padx=5, pady=5, sticky=W)

btn_ok = Button(window, text='OK', command=btn_ok_clicked)
btn_ok.grid(row=3, column=1, padx=5, pady=5, sticky=W)

lbl_vat = Label(window, text='VAT:')
lbl_vat.grid(row=4, column=0, padx=5, pady=5, sticky=E)

lbl_vat_value = Label(window, text='$0')
lbl_vat_value.grid(row=4, column=1, padx=5, pady=5, sticky=W)

lbl_total = Label(window, text='Total:')
lbl_total.grid(row=5, column=0, padx=5, pady=5, sticky=E)

lbl_total_value = Label(window, text='$0')
lbl_total_value.grid(row=5, column=1, padx=5, pady=5, sticky=W)
## MAIN PROGRAM ##
window.mainloop()