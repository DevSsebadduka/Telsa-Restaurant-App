import tkinter as tk
import logic as lg


root = tk.Tk()
root.state('zoomed')
root.title('Telsa Restaurant')
root.columnconfigure(1, weight=1)
root.rowconfigure(1, weight=1)
root.configure(background='#eaf2ef')







logo = tk.PhotoImage(file='telsaR.png')
resize_logo = logo.zoom(2, 2).subsample(2, 2)
logo_label = tk.Label(root, image=resize_logo, bg='#eaf2ef')
logo_label.place(relx=0.5, rely=0.3, anchor='center')

opening = tk.Label(root, text='Welcome to \n Telsa restaurant', font=('Mongolian Baiti', 30, 'bold'), fg='#912f56', bg='#eaf2ef')
opening.place(relx=0.5, rely=0.5, anchor='center')
btn_open = tk.Button(root, text='View Menu', bg="#0078d7", fg='white', font=('Mongolian Baiti', 12, 'bold'), width=15, height=2, command=lambda: lg.open_menu(root))
btn_open.place(relx=0.5, rely=0.65, anchor='center')

root.mainloop()
