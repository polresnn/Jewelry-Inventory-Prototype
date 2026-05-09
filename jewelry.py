#make a jewelry system that can show you how much materials you have the amount of them
#be able to make jewelry with the materials you own
#add them to another inventory
#deelte the materials from hte materials section
#be able to give it a price after you create the jewelry and post it in another side of the system

from tkinter import *
from tkinter import ttk
import json
import os

metals_quantity = {}
jewelry_type = {}

if os.path.exists("jewelry_inventory.json"):
    with open("jewelry_inventory.json","r") as f:
        jewelry_type = json.load(f)
else:
    jewelry_type = {}

if os.path.exists("metal_inventory.json"):
    with open("metal_inventory.json","r") as f:
        metals_quantity = json.load(f)
else:
    metals_quantity = {}


main_w = Tk()
main_w.geometry("500x500+600+200")
main_w.title("Jewelry shop")

def exit(first,second): #this repeats the process to withdraw a window and show a new one, when closed the withdrawed one re appears
    second.destroy()
    first.deiconify()

    with open("jewelry_inventory.json", "w") as f:
        json.dump(jewelry_type, f, indent=4)
    with open("metal_inventory.json", "w") as f:
        json.dump(metals_quantity, f, indent=4)



  # materials inventory section where you can add delete metals, add and delete quantity of them


def view():
    view_w = Tk()
    view_w.geometry("500x500+600+200")
    view_w.title("View material list")
    for i, n in metals_quantity.items():
            Label(view_w,text=f"{i} - {n} kg",font=("Arial",20)).pack()
    Button(view_w,text="Exit",command=view_w.destroy).pack()

def add_metal():
    add_metal_w = Tk()
    add_metal_w.geometry("500x500+600+200")
    add_metal_w.title("Add a metal")
    Label(add_metal_w,text="Add a metal",font=("Arial",20)).pack()
    metal_name = Entry(add_metal_w)
    metal_name.pack()
    Label(add_metal_w,text="Enter the amount",font=("Arial",20)).pack()
    amount = Entry(add_metal_w)
    amount.pack()
    def submit():
        metalAdd = metal_name.get()
        amountAdd = int(amount.get())
        metals_quantity[metalAdd] = amountAdd

    Button(add_metal_w,text="Submit",command=submit).pack()
    Button(add_metal_w,text="Exit",command=add_metal_w.destroy).pack()

def add_amount():
    add_amount_w = Tk()
    add_amount_w.geometry("500x500+600+200")
    add_amount_w.title("Add a metal")
    Label(add_amount_w,text="Add a amount to a metal").pack()
    pick_metal = ttk.Combobox(add_amount_w,values=list(metals_quantity.keys()))
    pick_metal.current(0)
    pick_metal.pack()

    Label(add_amount_w,text="Enter the amount you will add",font=("Arial",20)).pack()
    amount = Entry(add_amount_w)
    amount.pack()
    def submit():
        metal = pick_metal.get()
        amountAdd = int(amount.get())
        metals_quantity[metal] += amountAdd
    Button(add_amount_w,text="Submit",font=("Arial",20),command=submit).pack()    
    Button(add_amount_w,text="Exit",command=add_amount_w.destroy).pack()

def take_away():
    take_away_w = Tk()
    take_away_w.geometry("500x500+600+200")
    take_away_w.title("take away a metal amount")
    Label(take_away_w,text="take away a amount from a metal").pack()
    pick_metal = ttk.Combobox(take_away_w,values=list(metals_quantity.keys()))
    pick_metal.current(0)
    pick_metal.pack()

    Label(take_away_w,text="Enter the amount you will take away",font=("Arial",20)).pack()
    amount = Entry(take_away_w)
    amount.pack()
    def submit():
        metal = pick_metal.get()
        amountAdd = int(amount.get())
        if amountAdd <= metals_quantity[metal]:
            metals_quantity[metal] -= amountAdd
        else:
            Label(take_away_w,text="Not enough material").pack()
    Button(take_away_w,text="Submit",font=("Arial",20),command=submit).pack()    
    Button(take_away_w,text="Exit",command=take_away_w.destroy).pack()

def materials():
    inventory_w = Tk()
    inventory_w.geometry("500x500+600+200")
    inventory_w.title("Materials inventory")
    main_w.withdraw()
    inventory_menu = ["View materials","Add metals", "Add amount","Take away"]
    inventory_functions = [view
                            ,add_metal
                            ,add_amount
                            ,take_away]
    for i in range(len(inventory_menu)):
        Button(inventory_w,text=f"{inventory_menu[i]}", command=inventory_functions[i]).pack()

    Button(inventory_w,text="Exit",command=lambda:exit(main_w,inventory_w)).pack()


def create(): # this is a window section that allows the user to create jewelry out of the materials the materials inventory have, after created the jewelry adds into a list with
    #other jewelry and the materials get deleted from the materials list inventory, giving also a option to put a price on the jewelry and showing off details of the materials is made off
    
    create_w = Tk()
    create_w.geometry("500x500+600+200")
    create_w.title("Create jewelry")
    main_w.withdraw()

    Label(create_w,text="create a jewel",font=("Arial",20)).pack()

    choice = ttk.Combobox(create_w,values=["ring","bracelet","necklace","earrings"])
    choice.current(0)
    choice.pack()

    Label(create_w,text="Enter a description about the jewel",font=("Arial",20)).pack()

    description = Entry(create_w)
    description.pack()
    
    Label(create_w,text="Enter the price you want to sell it",font=("Arial",20)).pack()

    amount = Entry(create_w)
    amount.pack()
    def submit():
        jewelType = choice.get()
        amountAdd = int(amount.get())
        descriptionAdd = description.get()
        jewelry_type[descriptionAdd] = [jewelType,amountAdd]


    Button(create_w,text="Submit",font=("Arial",20),command=submit).pack()  
    Button(create_w,text="Exit",command=lambda:exit(main_w,create_w)).pack()

def shop(): #this window shows off all the jewelry in the store with descriptions and price
    shop_w = Tk()
    shop_w.geometry("500x500+600+200")
    shop_w.title("View jewelry list")

    # Create a canvas and scrollbar
    canvas = Canvas(shop_w)
    scrollbar = Scrollbar(shop_w, orient=VERTICAL, command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill=Y)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)
    canvas.configure(yscrollcommand=scrollbar.set)

    # Create a frame inside the canvas for content
    frame = Frame(canvas)
    canvas.create_window((0, 0), window=frame, anchor='nw')

    # Add Label widgets into the scrollable frame
    for desc, data in jewelry_type.items():
        jewel_type, price = data
        Label(frame, text=f"{jewel_type}: {desc}, ${price}", font=("Arial", 18), wraplength=350).pack(pady=5)

    # Update scroll region whenever widgets change
    def on_frame_config(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    frame.bind("<Configure>", on_frame_config)

    # Exit button outside scrollable area
    Button(shop_w, text="Exit", command=shop_w.destroy).pack(side=LEFT)

Label(main_w, text="Jewelry shop",font=("Arial",20)).pack()
menu_list = ["Material inventory", "Create jewelry", "Jewelry inventory"]
menu_functions = [materials,create,shop]
for i in range(len(menu_list)):
    Button(main_w,text=f"{menu_list[i]}", command=menu_functions[i]).pack()

Button(main_w,text="Exit",command=main_w.destroy).pack()

main_w.mainloop()
 
