from tkinter import *
from random import randint

root = Tk()
root.title("Movie Generator")
root.geometry('1600x850')

# color
root.configure(bg='#FFFFCC')  # background

# frame
# iframe = Frame(root, bg='lightblue', width=200, height=200, bd=3, relief=RIDGE) #Image frame left corner
# iframe.pack(side=TOP, anchor=NW, padx=5, pady=5)


# bframe = Frame(root, bg='white', width=800, height=600, bd=3, relief=RIDGE)
# bframe.pack(side=TOP, anchor=E, padx=5, pady=100)

toplbl = Label(
    root,
    text="Welcome to your Movie Generator!\nPlease choose the genre you would like\nand I will provide a recomendation!",
    bg='#FDB632',
    font=('Georgia', '20', 'bold')
)
toplbl.pack(padx=20, pady=100)


def open_Toplevelcom():
    top1 = Toplevel(root)
    # title
    top1.title("Comedy Movie")
    # size
    top1.geometry("300x300")

    T = Text(top1, height=12, width=50)

    # Create label
    HomeAlone = Label(
        top1,
        text="Home Alone",
        font=("Times New Roman", 14),
        bg='#EDE092'
    )

    Fact1 = """ 
        Released: 1990  

       Stars: Macaulay Culkin, \n\tJoe Pesci, Daniel Stern  

       Director: Chris Columbus  

       Rating: PG  

       Duration: 1h 43m  

       Metascore: 63 """

    HomeAlone.pack()
    T.pack()

    # Insert The Fact.
    T.insert(END, Fact1)

    # exit button
    btnxc = Button(top1, text="Exit", command=top1.destroy)
    btnxc.pack()

    HomeAlone.pack()
    T.pack()
    # button1.pack()

    # Insert The Fact.
    T.insert(END, Fact1)

    # display until closed manualy
    top1.mainloop()


def open_Toplevelrom():
    # cursor = heart
    # create widget
    top2 = Toplevel()
    # Define title for window
    top2.title("Romance Movie")

    # specify size
    top2.geometry("300x300")

    # Create text widget and specify size.
    T = Text(top2, height=12, width=50)

    # Create label
    LaLaLand = Label(top2, text="La La Land", font=("Gigi", 20), bg="#E9AFBE")

    Fact2 = """ 
    Released: 2016  

    Stars: Ryan Gosling, Emma Stone, \n\tRosemarie DeWitt  

    Director: Damien Chazelle  

    Rating: PG-13  

    Duration: 2h 8m  

    Metascore: 94 
    """

    LaLaLand.pack()
    T.pack()

    # Insert The Fact.
    T.insert(END, Fact2)

    # exit button
    btnxr = Button(top2, text="Exit", command=top2.destroy)
    btnxr.pack()
    # Display until closed manually
    top2.mainloop()


def open_Toplevelhor():

    # create widget
    top3 = Toplevel()

    # Define title for window
    top3.title("Horror Movie")

    # specify size
    top3.geometry("400x400")

    # Create text widget and specify size.
    T = Text(top3, height=12, width=50)

    # Create label
    TheConjur = Label(top3, text="The Conjuring", font=("Chiller", 20), bg="#FA554C")

    Fact3 = """ 
           Released: 2013 

        Stars: Patrick Wilson, \n\tVera Farmiga, Ron Livingston,\n\tLili Taylor 

        Director: James Wan 

        Rating: R 

        Duration: 1h 52m 

        Metascore: 68 



         """

    TheConjur.pack()
    T.pack()

    # exit button
    btnxh = Button(top3, text="Exit", command=top3.destroy)
    btnxh.pack()

    # Insert The Fact.
    T.insert(END, Fact3)

    # Display until closed manually
    top3.mainloop()


def open_Toplevelact():

    # create widget
    top4 = Toplevel()

    # Define title for window
    top4.title("Action Movie")

    # specify size
    top4.geometry("300x300")

    # Create text widget and specify size.
    T = Text(top4, height=12, width=50)

    # Create label
    IronMan = Label(top4, text="Iron Man", font=("", 14, "bold"), bg="#70D35A")

    Fact4 = """ 

        Released: 2008 

        Stars: Robert Downey Jr., \n\tGwyneth Paltrow, Terrence \n\tHoward, Jeff Bridges	 

        Director: Jon Fevreau 

        Rating: PG-13 

        Duration: 2h 5m 

        Metascore: 79 



        """

    IronMan.pack()
    T.pack()

    # Insert The Fact.
    T.insert(END, Fact4)

    # exit button
    btnxa = Button(top4, text="Exit", command=top4.destroy)
    btnxa.pack()

    # Display until closed manually
    top4.mainloop()

    # display until closed manualy
    top4.mainloop()


def open_Topleveldoc():

    # create widget
    top5 = Toplevel()

    # Define title for window
    top5.title("Documentary")

    # specify size
    top5.geometry("300x300")

    # Create text widget and specify size.
    T = Text(top5, height=12, width=50)

    # Create label
    Neighbor = Label(
        top5,
        text="Won't You Be My Neighbor?",
        font=("Bodoni MT", 14),
        bg="#64A9DD"
    )

    Fact5 = """ 

        Released: 2018 

        Stars: Fred Rogers 

        Director: Morgan Neville, \n\tMargaret Whitmer, Tom Junod 

        Rating: PG-13 

        Duration: 1h 35m 

        Metascore: 85 



         """

    Neighbor.pack()
    T.pack()

    # Insert The Fact.
    T.insert(END, Fact5)

    # exit button
    btnxd = Button(top5, text="Exit", command=top5.destroy)
    btnxd.pack()

    # Display until closed manually
    top5.mainloop()
    # exit button
    btnxd = Button(top5, text="Exit", command=top5.destroy)
    btnxd.pack()
    # display until closed manualy
    top5.mainloop()


# button click
def clicked():
    toplbl.configure(text="Here you go!", font=('Georgia', '20', 'bold'))


# button hover effect
def on_hover(event):
    event.widget.configure(bg="#1A6161", font=("Algerian", 16))


def on_default(event):
    event.widget.configure(bg="#279B9B", font=("Algerian", 15))


# Comedy
btn1 = Button(
    root,
    text="Comedy",
    bg="#279B9B",
    font=("Algerian", 15),
    anchor='center',
    width=52,
    height=1,
    cursor="spraycan",
    command=lambda: [clicked(), open_Toplevelcom()]
)
btn1.bind('<Enter>', on_hover)
btn1.bind('<Leave>', on_default)
btn1.pack(anchor='center', padx=10, pady=10)

# Romance
btn2 = Button(
    root,
    text="Romance",
    bg="#279B9B",
    font=("Algerian", 15),
    anchor='center',
    width=52,
    height=1,
    cursor="heart",
    command=lambda: [clicked(), open_Toplevelrom()]
)
btn2.bind('<Enter>', on_hover)
btn2.bind('<Leave>', on_default)
btn2.pack(anchor='center', padx=10, pady=10)

# Horror
btn3 = Button(
    root,
    text="Horror",
    bg="#279B9B",
    font=("Algerian", 15),
    anchor='center',
    width=52,
    height=1,
    cursor="spider",
    command=lambda: [clicked(), open_Toplevelhor()]
)
btn3.bind('<Enter>', on_hover)
btn3.bind('<Leave>', on_default)
btn3.pack(anchor='center', padx=10, pady=10)

# Action
btn4 = Button(
    root,
    text="Action",
    bg="#279B9B",
    font=("Algerian", 15),
    anchor='center',
    width=52,
    height=1,
    cursor="pirate",
    command=lambda: [clicked(), open_Toplevelact()]
)
btn4.bind('<Enter>', on_hover)
btn4.bind('<Leave>', on_default)
btn4.pack(anchor='center', padx=10, pady=10)

# Documentary
btn5 = Button(
    root,
    text="Documentary",
    bg="#279B9B",
    font=("Algerian", 15),
    anchor='center',
    width=52,
    height=1,
    cursor="man",
    command=lambda: [clicked(), open_Topleveldoc()]
)
btn5.bind('<Enter>', on_hover)
btn5.bind('<Leave>', on_default)
btn5.pack(anchor='center', padx=10, pady=10)

root.mainloop()