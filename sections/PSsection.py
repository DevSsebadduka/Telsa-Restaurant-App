import tkinter as tk
import logic as lg

# Initialize globals so they exist when imported
pay_1 = None
pay_2 = None
pay_3 = None
pay_4 = None
coupon_entry = None
serv_btn1 = None
serv_btn2 = None
pay_window = None
card_window = None
bank_window = None

def create_ps_section(root):
    global pay_1, pay_2, pay_3, pay_4, serv_btn1, serv_btn2, coupon_entry
    
    #payment and service section
    history_sec = tk.Frame(root, bg='#912f56', width=500)
    history_sec.grid(column=2, row=1, sticky='nsew')

    #payment methods
    pay_mthd = tk.Label(history_sec, text='Payment Methods', font=('Mongolian Baiti', 20, 'bold'), bg='#912f56', fg='white')
    pay_mthd.pack(pady=(10, 0))

    #payment buttons
    pay_1 = tk.Button(history_sec, text='Mobile Money', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat' , command=lambda: lg.change_color(pay_1))
    pay_1.pack(pady=(30,0), padx=10)
    pay_2 = tk.Button(history_sec, text='Credit/Debit Card', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: lg.change_color(pay_2))
    pay_2.pack(pady=(20,0), padx=10)
    pay_3 = tk.Button(history_sec, text='Bank Option', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: lg.change_color(pay_3))
    pay_3.pack(pady=(20,0), padx=10)
    pay_4 = tk.Button(history_sec, text='Cash', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: lg.change_color(pay_4))
    pay_4.pack(pady=(20, 0), padx=10)
    #service type
    serv_title = tk.Label(history_sec, text='Service Type:', font=('Mongolian Baiti', 20, 'bold'), bg='#912f56', fg='white')
    serv_title.pack(pady=(40, 0), padx=10)
    #service buttons
    serv_btn1 = tk.Button(history_sec, text='Dine In', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: lg.change_color1(serv_btn1))
    serv_btn1.pack(pady=(20,0), padx=10)
    serv_btn2 = tk.Button(history_sec, text='Take Away', bg='white', fg='black', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: lg.change_color1(serv_btn2))
    serv_btn2.pack(pady=(20,0), padx=10)

    #confirm and clear buttons
    conf_btn = tk.Button(history_sec, text='Confirm Order', bg='#0078d7', fg='white', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: lg.confirm_order(pay_1))
    conf_btn.pack(pady=(30,0), padx=10)
    clear_btn = tk.Button(history_sec, text='Clear Order', bg='lightcoral', fg='white', font=('Arial', 12, 'bold'), width=20, relief='flat', command=lambda: [lg.reset_order(), lg.clear_all()])
    clear_btn.pack(pady=(10, 0), padx=10)

    #coupon code entry
    coupon = tk.Label(history_sec, text='Have a coupon code?', font=('Arial', 12, 'italic'), bg='#912f56', fg='white')
    coupon.pack(pady=(70,0), padx=10)
    coupon_entry = tk.Entry(history_sec, width=25)
    coupon_entry.pack(pady=5, padx=10)
    coupon_btn = tk.Button(history_sec, text='Apply Coupon', bg='white', fg='black', font=('Arial', 10,), width=15, relief='flat', command=lambda: lg.coupon_code())
    coupon_btn.pack(pady=5, padx=10)
