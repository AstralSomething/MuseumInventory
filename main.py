import tkinter as tk
from tkinter import *
import pandas

data = {
    'Items' : [],
    'Color' : [],
    'Age (Years)' : []
}

def get_item_value():
    value = itemVar.get()
    print(f"Entry value: {value}")
    return value

def get_color_value():
    value = colorVar.get()
    print(f"Entry value: {value}")
    return value

def get_year_value():
    value = yearVar.get()
    print(f"Entry value: {value}")
    return value

root = tk.Tk()
root.title("Get Variable from Button")
root.geometry("400x300")

itemLabel = tk.Label(root, text="Enter Item")
itemLabel.pack()

itemVar = tk.StringVar()
entry = tk.Entry(root, textvariable=itemVar)
entry.pack(pady=10)


colorLabel = tk.Label(root, text="Enter Color")
colorLabel.pack()

colorVar = tk.StringVar()
color = tk.Entry(root, textvariable=colorVar)
color.pack(pady=10)


yearLabel = tk.Label(root, text="Enter Age in Years")
yearLabel.pack()

yearVar = tk.IntVar()
year = tk.Entry(root, textvariable=yearVar)
year.pack(pady=10)

def run_these_things():
    currentItem = get_item_value()
    currentColor = get_color_value()
    currentYear = get_year_value()

    print(currentItem)
    print(currentColor)
    print(currentYear)

    data['Items'].append(currentItem)
    data['Color'].append(currentColor)
    data['Age (Years)'].append(currentYear)

button = tk.Button(root, text="Get Value", command=run_these_things)

button.pack()

root.mainloop()

dataFrame = pandas.DataFrame(data)

file_path = "C:\School\MuseumInventory\MuseumInventory.xlsx"

dataFrame.to_excel(file_path, index=False)

print('Done')