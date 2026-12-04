from tkinter import *

# create a window
window = Tk()
window.title('Demo GUI 01') # set window's title
window.geometry("300x200")  # set window's dimension

# create a widget (Label)
lbl_hello = Label(window, text='Hello GUI') # set label's text
lbl_hello.grid(row=0, column=0)             # set label's position

# create a widget (Button)
btn_ok = Button(window, text='OK')
btn_ok.grid(row=0, column=1)

# run the main loop
window.mainloop()