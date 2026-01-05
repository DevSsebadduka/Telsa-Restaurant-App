import tkinter as tk
import sections.PSsection as ps
import sections.foodsection as fs
import sections.ordersection as os
from tkinter import messagebox as mb



#----------------------------------------------------collcetion of global variables----------------------------------------------------#
new_order = {}
current_orders = []
quantity = {}
order_widgets = {}
item_prices = {}
price_widgets = {} 
total = 0

#----------------------------------------------------functions----------------------------------------------------#
#open window menu function
def open_menu(root):
    for widget in root.winfo_children():
        widget.destroy()
    root.configure(background='#912f56')
    # Configure grid for the menu layout
    root.columnconfigure(0, weight=0) # Food section (fixed)
    root.columnconfigure(1, weight=1) # Order section (expands)
    root.columnconfigure(2, weight=0) # Payment section (fixed)
    root.rowconfigure(0, weight=0)    # Header (fixed height)
    root.rowconfigure(1, weight=1)    # Sections (expand)
    
#heading
    heading = tk.Label(root, text='Telsa Restaurant', font=('Mongolian Baiti', 30, 'bold'), fg='#eaf2ef', bg='#912f56')
    heading.grid(column=0, row=0, columnspan=3, sticky='ew')
    fs.create_food_section(root)
    os.create_order_section(root)
    ps.create_ps_section(root)

#coupon function
def coupon_code():
    if ps.coupon_entry.get() == 'ADAMTHEGOAT':
        mb.showinfo('Coupon Applied', 'You have received a 10% discount on your total bill!')
        final_confirm()
        clear_all()
    else:
        mb.showerror('Invalid Coupon', 'The coupon code you entered is invalid.')

#color change for our buttons
def change_color(button):
    button.config(bg='blue', fg='white')
def change_color1(button):
    button.config(bg='red', fg='white')
def change_back(button):
    button.config(bg='white', fg='black')
def clear_all():
        reset_order()
        for btn in [ps.pay_1, ps.pay_2, ps.pay_3, ps.pay_4, ps.serv_btn1, ps.serv_btn2]:
            change_back(btn)

def add_order(food, price):
    if food in quantity and item_prices:
        quantity[food] += 1
        order_widgets[food].config(text=str(quantity[food]))
        item_prices[food] = price * quantity[food]
        price_widgets[food].config(text=f'shs.{item_prices[food]:,}')

    else:
        quantity[food] = 1
        item_prices[food] = price

        current_orders.append(food)

        #create a mini frame for each order item
        mini_frame = tk.Frame(os.order_sec, bg='#e0e3e2')
        mini_frame.pack(fill='x')
        mini_frame.columnconfigure(0, weight=0, minsize=140)
        mini_frame.columnconfigure(1, weight=1)
        mini_frame.columnconfigure(2, weight=0, minsize=80)

        new_item = tk.Label(mini_frame, text=f'{len(current_orders)}. {food}', bg='#e0e3e2', fg='black', font=('Arial', 13))
        new_item.grid(row=0, column=0, sticky='w', padx=10, pady=10)

        item_qty = tk.Label(mini_frame, text='1', bg='#e0e3e2', fg='black', font=('Arial', 13))
        item_qty.grid(row=0, column=1)

        item_price = tk.Label(mini_frame, text=f'shs.{price:,}', bg='#e0e3e2', fg='black', font=('Arial', 13))
        item_price.grid(row=0, column=2, sticky='e', padx=30, pady=10)

        order_widgets[food] = item_qty
        price_widgets[food] = item_price
        new_order[food] = new_item

#confirm order and generate receipt
def confirm_order(button):
    #cget('bg') method is to get current color of button
    if ps.pay_1.cget('bg') == 'blue' and (ps.serv_btn1.cget('bg') == 'red' or ps.serv_btn2.cget('bg') == 'red'):
        ps.pay_window = tk.Toplevel()
        ps.pay_window.title("Payment Methods")
        ps.pay_window.geometry("300x200")
        tk.Label(ps.pay_window, text="Choose Payment Method", font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Button(ps.pay_window, text='Airtel Money', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=final_confirm).pack(pady=5)
        tk.Button(ps.pay_window, text='MTN Mobile Money', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=final_confirm).pack(pady=5)


    elif ps.pay_2.cget('bg') == 'blue' and (ps.serv_btn1.cget('bg') == 'red' or ps.serv_btn2.cget('bg') == 'red'):
        ps.card_window = tk.Toplevel()
        ps.card_window.title("Credit/Debit Card")
        ps.card_window.geometry("300x220")
        tk.Label(ps.card_window, text="Enter Card Details", font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Label(ps.card_window, text="Card Number:").pack()
        tk.Entry(ps.card_window).pack()
        tk.Label(ps.card_window, text="Expiry Date:").pack()
        tk.Entry(ps.card_window).pack()
        tk.Label(ps.card_window, text="CVV:").pack()
        tk.Entry(ps.card_window).pack()
        tk.Button(ps.card_window, text='Submit', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=final_confirm).pack(pady=10)

    elif ps.pay_3.cget('bg') == 'blue' and (ps.serv_btn1.cget('bg') == 'red' or ps.serv_btn2.cget('bg') == 'red'):
        ps.bank_window = tk.Toplevel()
        ps.bank_window.title("Bank Option")
        ps.bank_window.geometry("300x200")
        tk.Label(ps.bank_window, text="Choose Bank Option", font=('Arial', 12, 'bold')).pack(pady=10)
        tk.Button(ps.bank_window, text='Internet Banking', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=final_confirm).pack(pady=5)
        tk.Button(ps.bank_window, text='Bank Transfer', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=final_confirm).pack(pady=5)
    
    elif ps.pay_4.cget('bg') == 'blue' and (ps.serv_btn1.cget('bg') == 'red' or ps.serv_btn2.cget('bg') == 'red'):
        mb.showinfo('Order Confirmed', 'You have chosen to pay with Cash upon delivery/dine-in.')
        final_confirm()
    else:
        mb.showwarning('Incomplete Selection', 'Please select a payment method and service type before confirming your order.')

def final_confirm():
    total = sum(item_prices.values())
    if ps.coupon_entry.get().strip() == 'ADAMTHEGOAT':
        total = total * 0.9
    #generate receipt
    filename = f'receipt.txt'
    with open(filename, 'w') as file:
            file.write('----------TELSA RESTAURANT RECEIPT-------\n')

            for food, qty in quantity.items():
                price_total = item_prices[food]
                file.write(f'{food} x{qty} - shs.{item_prices[food]:,}\n')
            file.write("-" * 30 + '\n')
            file.write(f'Total Bill: {total:,}\n')
            file.write('Thank You for dining with us! Hope to see you again')
    mb.showinfo('Order Confirmed', f'Your order has been confirmed!\nTotal Amount: shs.{total:,}\nThank you for dining with us!\n A receipt has been saved as {filename}.')
    reset_order()
    clear_all()


#reset our order page for new orders
def reset_order():
    if ps.pay_window: ps.pay_window.destroy()
    for widget in os.order_sec.winfo_children():
        if widget != os.order_title and widget != os.header_frame:
            widget.destroy()
    new_order.clear()
    current_orders.clear()
    quantity.clear()
    item_prices.clear()
    order_widgets.clear()
    price_widgets.clear()
    total = 0