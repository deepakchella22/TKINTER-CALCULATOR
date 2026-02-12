import tkinter as tk
root=tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
entry=tk.Entry(root,width=20,font=("Arial",20),borderwidth=5,relief="ridge")
entry.grid(row=0,column=0,columnspan=4,padx=10,pady=20)
def click(number):
    current=entry.get()
    entry.delete(0,tk.END)
    entry.insert(0,str(current)+str(number))
def clear():
    entry.delete(0,tk.END)
def equal():
    try:
        result= eval(entry.get())
        entry.delete(0,tk.END)
        entry.insert(0,result)
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Error")
buttons =[
    ('7',1,0),('8',1,1),('9',1,2),('/',1,3),
    ('4',2,0),('5',2,1),('6',2,2),('*',2,3),
    ('1',3,0),('2',3,1),('3',3,2),('-',3,3),
    ('0',4,0),('AC',4,1),('=',4,2),('+',4,3),
]
for (text,row,col) in buttons:
    if text=="AC":
        tk.Button(root,text=text,width=5,height=2,font=("Arial",15),
                  command=clear).grid(row=row,column=col,padx=5,pady=5)
    elif text=="=":
        tk.Button(root,text=text,width=5,height=2,font=("Arial",15),
                  command=equal).grid(row=row,column=col,padx=5,pady=5)
    else:
        tk.Button(root,text=text,width=5,height=2,font=("Arial", 15),
                  command=lambda t=text: click(t)).grid(row=row,column=col,padx=5,pady=5)
root.mainloop()
