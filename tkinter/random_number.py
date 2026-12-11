import tkinter as tk 
import random


window = tk.Tk()
window.title('random project')
window.geometry("800x600")
window.config(background= '#000000')
window.resizable(width=False, height= False)

def click():
    print(f'кнопка была нажата')
    text_label.config(text='Кнопка была нажата!')

def empty():
    print(f'')
    text_label.config(text="")


def randoms():
    random_number = random.randint(1,200)
    print(f'Рандомайзер запущен выпало число: {random_number}')
    number_label.config(text=(random_number))
    colors = ["#FF009D","#4E46F1","#02FFE6","#A2B0FF","#F97EE2",'#884DBF','purple' ]
    random_color = random.choice(colors)
    print(f'выпал цвет: {random_color}')
    window.config(background=random_color)

label = tk.Label(window, text="текст")
label.pack(padx=10, pady=10)
label.config(background="#884DBF",
            foreground='white',
            font=('Arial',26,'bold'),
            padx='25',
            pady='25',)

text_label = tk.Label(window, text="",
            foreground='black',
            font=('Times new roman',16,'bold'),
            padx='50',
            pady='10',
            width='20')
text_label.pack()


text_button = tk.Button(window, text= 'нажать',
                        background= "#5F3586",
                        foreground="#FFFFFF",
                        font=('Times new roman',15,'bold'),
                        padx='30',
                        pady='5',
                        command=click )
text_button.pack(pady=10)


killa_label = tk.Button(window, text='сбросить',
                    background="#5F3586",
                    foreground='white',
                    font=('Times new roman',15,'bold'),
                    padx=50,
                    pady=5,
                    command=empty)
killa_label.pack(pady=10)

number_label = tk.Label(window, text="",
            foreground='black',
            font=('Times new roman',20,'bold'),
            padx='50',
            pady='10',
            width='20')
number_label.pack()

number_button = tk.Button(window, text= 'рандомайзер',
                        background= "#5F3586",
                        foreground="#FFFFFF",
                        font=('Times new roman',25,'bold'),
                        padx='67',
                        pady='10',
                        command=randoms)
number_button.pack(pady=10)

window.mainloop()