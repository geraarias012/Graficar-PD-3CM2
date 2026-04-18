import sys
sys.path.append('.')
import Graficas.Graficas as lam
from Graficas.Graficas import graficarPastel 
from Graficas.Graficas import graficarBarras
from Graficas.Graficas import graficarArea


import tkinter as tk
window = tk.Tk()
window.title( "Graficador de datos" )
window.geometry( '500x500' )
window.resizable(width=False, height=False)
window.configure(bg = 'darkblue')

def grafBarr():
    lam.graficarBarras(
        a = in0.get(),
        b = in1.get(),
        c = in2.get(),
        d = in3.get(),
        e = in4.get(),
        f = in5.get(),
        g = in6.get(),
        h = in7.get(),
        i = in8.get(),
        j = in9.get()
    )
    
def grafPast():
    lam.graficarPastel(
        a = in0.get(),
        b = in1.get(),
        c = in2.get(),
        d = in3.get(),
        e = in4.get(),
        f = in5.get(),
        g = in6.get(),
        h = in7.get(),
        i = in8.get(),
        j = in9.get()
    )

def grafArea():
    lam.graficarArea(
        a = in0.get(),
        b = in1.get(),
        c = in2.get(),
        d = in3.get(),
        e = in4.get(),
        f = in5.get(),
        g = in6.get(),
        h = in7.get(),
        i = in8.get(),
        j = in9.get()
    )

a = tk.StringVar()
b = tk.StringVar()
c = tk.StringVar()
d = tk.StringVar()
e = tk.StringVar()
f = tk.StringVar()
g = tk.StringVar()
h = tk.StringVar()
i = tk.StringVar()
j = tk.StringVar()

#Entradas
in0 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in0.place(x=40, y=80)

in1 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in1.place(x=40, y=140)

in2 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in2.place(x=40, y=200)

in3 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in3.place(x=40, y=260)

in4 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in4.place(x=40, y=320)

in5 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in5.place(x=270, y=80)

in6 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in6.place(x=270, y=140)

in7 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in7.place(x=270, y=200)

in8 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in8.place(x=270, y=260)

in9 = tk.Entry(window, width=30, relief='flat', bg='#fff'); in9.place(x=270, y=320)


#Botones
boton1 =  tk.Button(window, text="Barras horizontal", command=grafBarr, cursor='hand2', bg='darkred', width=15, relief="flat", font=("Arial", 12, "bold"))
boton1.place(x=5, y=400)

boton2 =  tk.Button(window, text="Pastel", command=grafPast, cursor='hand2', bg='darkred', width=15, relief="flat", font=("Arial", 12, "bold"))
boton2.place(x=170, y=400)

boton3 =  tk.Button(window, text="Area", command=grafArea, cursor='hand2', bg='darkred', width=15, relief="flat", font=("Arial", 12, "bold"))
boton3.place(x=335, y=400)




label1 = tk.Label(window, text = "Ingrese los datos que desea graficar: ", bg = 'darkblue', fg='black', font=("Conic Sans Ms", 14, "bold"))
label1.pack()
label2 = tk.Label(window, text = "Datos en x: ", bg = 'darkblue', fg='black', font=("Conic Sans Ms", 12, "bold"))
label2.pack()
label2.place(x=40, y=40)
label3 = tk.Label(window, text = "Datos en y: ", bg = 'darkblue', fg='black', font=("Conic Sans Ms", 12, "bold"))
label3.pack()
label3.place(x=270, y=40)


window.mainloop()