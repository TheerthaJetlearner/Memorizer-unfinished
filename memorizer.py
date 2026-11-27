from tkinter import *

master = Tk()
master.title("Memorizer")

def openFile():
    fin=askopenfile(title='Open File')]
    if fin is not None:
        listbox.delete(0,END)
        items = fin.readlines()
        for item in items:
            listbox.insert(END, item.strip())

def saveFile():
    fout=asksaveasfile(defaultextension=".txt")
    if fout is not None:
        for item in listbox.get(0,END):
            print(item.strip(),file=fout)
        listbox.delete(0,END)

def addItem():
    listbox.insert(END,item.get())
    listbox.delete(0,END)
            
    
