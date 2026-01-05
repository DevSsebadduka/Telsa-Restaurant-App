import tkinter as tk
import items as it
import logic as lg


def create_food_section(root):
    #food section
    food_sec = tk.Frame(root, bg='#912f56', width=200)
    food_sec.grid(column=0, row=1, sticky='nsew')

    #food section title and contents
    title = tk.Label(food_sec, text='Food Section', font=('Mongolian Baiti', 20, 'bold'), bg='#912f56', fg='white')
    title.pack(pady=10, padx=20)

    #starter items
    starter = tk.Label(food_sec, text='Starters', font=('Arial', 12, 'bold'), bg='#912f56', fg='white')
    starter.pack(pady=5, padx=20)
    for item in it.starters:
        btn = tk.Button(food_sec, text=f'{item} - shs.{it.starters[item]:,}', bg='white', fg='black', font=('Arial', 10), width=18, relief='flat', command=lambda i=item, p=it.starters[item]: lg.add_order(i, p))
        btn.pack(pady=5, padx=20)

    #soup items
    soup = tk.Label(food_sec, text='Soups', font=('Arial', 12, 'bold'), bg='#912f56', fg='white')
    soup.pack(pady=5, padx=20)
    for item in it.soups:
        btn = tk.Button(food_sec, text=f'{item} - shs.{it.soups[item]:,}', bg='white', fg='black', font=('Arial', 10), width=18, relief='flat', command=lambda i=item, p=it.soups[item]: lg.add_order(i, p))
        btn.pack(pady=5, padx=20)

    #juice items
    juice = tk.Label(food_sec, text='Juices', font=('Arial', 12, 'bold'), bg='#912f56', fg='white')
    juice.pack(pady=5, padx=20)
    for item in it.juices:
        btn = tk.Button(food_sec, text=f'{item} - shs.{it.juices[item]:,}', bg='white', fg='black', font=('Arial', 10), width=18, relief='flat', command=lambda i=item, p=it.juices[item]: lg.add_order(i, p))
        btn.pack(pady=5, padx=20)
