from tkinter import *

## EVENT HANDLERS ##
def cb_languages_clicked():
    languages = []
    if java_var.get() == True:
        languages.append('Java')
    if python_var.get() == True:
        languages.append('Python')
    if csharp_var.get() == True:
        languages.append('C#')

    # join list items to string
    languages = ', '.join(languages)
    # set text to lbl_languages
    if languages == '':
        lbl_languages.configure(text=f'Programming Laguages: None')
    else:
        lbl_languages.configure(text=f'Programming Laguages: {languages}')

## CREATE WINDOW ##
window = Tk()
window.title('Demo checkbox')
window.geometry('300x250')

## CREATE WIDGETS ##
java_var = BooleanVar()
java_var.set(False)

python_var = BooleanVar()
python_var.set(True)

csharp_var = BooleanVar()
csharp_var.set(False)

cb_java = Checkbutton(window, text='Java', var=java_var, command=cb_languages_clicked)
cb_java.grid(row=0, column=0, padx=5, pady=5, sticky=W)

cb_python = Checkbutton(window, text='Python', var=python_var, command=cb_languages_clicked)
cb_python.grid(row=1, column=0, padx=5, pady=5, sticky=W)

cb_csharp = Checkbutton(window, text='C#', var=csharp_var, command=cb_languages_clicked)
cb_csharp.grid(row=2, column=0, padx=5, pady=5, sticky=W)

lbl_languages = Label(window, text='Programming Laguages: Python')
lbl_languages.grid(row=4, column=0, padx=5, pady=5, sticky=W)

## MAIN PROGRAM ##
window.mainloop()