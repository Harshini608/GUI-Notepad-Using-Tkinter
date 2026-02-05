from tkinter import *
from tkinter.messagebox import showinfo
from  tkinter.filedialog import askopenfilename,asksaveasfilename
import os
def newFile():
    global file
    root.title("Untitled-Notepad")
    file=None
    Textarea.delete(1.0,END)
def openFile():
    global file
    file=askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text documents","*.txt")])
    if file== "":
        file=None
    else:
        root.title(os.path.basename(file)+"-Notepad")
        Textarea.delete(1.0,END)
        f=open(file,"r")
        Textarea.insert(1.0,f.read())
def saveFile():
    global file
    if file==None:
        file=asksaveasfilename(initialfile='Untitled.txt',defaultextension=".txt",filetypes=[("All Files","*.*"),("Text documents","*.txt")])
        if file=="":
            file=None
        else:
            # save as new file
            f  =open(file,"w")
            f.write(Textarea.get(1.0,END))
            f.close()
            root.title(os.path.basename(file)+"Notepad")
            print("File saved")

    else:
        #  save the file
        f  =open(file,"w")
        f.write(Textarea.get(1.0,END))
        f.close()

def quitApp():
    root.destroy()
def cut():
    Textarea.event_generate(("<<Cut>>"))
def copy():
   Textarea.event_generate(("<<Copy>>"))
def paste():
    Textarea.event_generate(("<<Paste>>"))
def about():
    showinfo("Notepad","Notepad by code with Harshini")
if __name__ =="__main__":
    root=Tk()
    root.title("Untitled-Notepad")
    # root.wm_iconbitmap("1.ico")
    root.geometry("644x788")
    Textarea=Text(root,font="lucida 13")
    Textarea.pack(expand=True,fill=BOTH)
    file=None
    # To create a menubar
    MenuBar=Menu(root)
    # Filemenu starts
    FileMenu=Menu(MenuBar,tearoff=0)
    # To open the new file
    FileMenu.add_command(label="New",command=newFile)
    # To open the existing file
    FileMenu.add_command(label="Open",command=openFile)
    # To save the currentfile
    FileMenu.add_command(label="Save",command=saveFile)
    FileMenu.add_separator()
    FileMenu.add_command(label="Exit",command=quitApp)
    MenuBar.add_cascade(label="File",menu=FileMenu)

    # FileMenu starts here

    # Edit Menu starts
    EditMenu=Menu(MenuBar,tearoff=0)
    # the features of cyt copy and paste
    EditMenu.add_command(label="Cut",command=cut)
    EditMenu.add_command(label="Copy",command=copy)
    EditMenu.add_command(label="Paste",command=paste)
    MenuBar.add_cascade(label="Edit",menu=EditMenu)
    

    # Help Menu starts
    HelpMenu=Menu(MenuBar,tearoff=0)
    HelpMenu.add_command(label="About Notepad",command=about)
    MenuBar.add_cascade(label="help",menu=HelpMenu)
    root.config(menu=MenuBar)

    # Adding scrollbar
    Scroll=Scrollbar(Textarea)
    Scroll.pack(side=RIGHT,fill=Y)
    Scroll.config(command=Textarea.yview)
    Textarea.config(yscrollcommand=Scroll.set)

    root.mainloop()