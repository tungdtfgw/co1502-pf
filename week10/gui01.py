from tkinter import *

# event-handler
def btn_ok_clicked():
    name = txt_name.get()
    lbl_hello.configure(text=f'Hello {name}')

# create a window
window = Tk()
window.title('Demo GUI 01') # set window's title
window.geometry("300x200")  # set window's dimension

# create a widget (Entry)
txt_name = Entry(window, width=10)
txt_name.grid(row=0, column=0)

# create a widget (Button)
btn_ok = Button(window, text='OK', command=btn_ok_clicked)
btn_ok.grid(row=0, column=1)

# create a widget (Label)
lbl_hello = Label(window, text='Hello GUI') # set label's text
lbl_hello.grid(row=0, column=2)             # set label's position

# run the main loop
window.mainloop()