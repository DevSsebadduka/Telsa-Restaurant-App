import tkinter as tk

order_sec = None
order_title = None
header_frame = None

def create_order_section(root):
    global order_sec, order_title, header_frame
    #order section
    order_sec = tk.Frame(root, bg="#e0e3e2", width=300)
    order_sec.grid(column=1, row=1, sticky='nsew')
    order_title = tk.Label(order_sec, text='Order Section', font=('Mongolian Baiti', 20, 'bold'), bg='#e0e3e2', fg='black')
    order_title.pack(pady=10)

    #contains item order, quantity and pricing
    header_frame = tk.Frame(order_sec, bg='lightgrey')
    header_frame.pack(fill='x')

    #item order
    item_order = tk.Label(header_frame, text='Item Order:', font=('Arial', 12, 'bold'), bg='lightgrey', fg='black')
    item_order.pack(pady=5, side='left', anchor='n', padx=30)

    #quantity
    qty_item = tk.Label(header_frame, text='Quantity:', font=('Arial', 12, 'bold'), bg='lightgrey', fg='black')
    qty_item.pack(pady=5, side='left', anchor='n', padx=355)

    #pricing
    price_item = tk.Label(header_frame, text='Price:', font=('Arial', 12, 'bold'), bg='lightgrey', fg='black')
    price_item.pack(pady=5, side='left', anchor='n', padx=60)
