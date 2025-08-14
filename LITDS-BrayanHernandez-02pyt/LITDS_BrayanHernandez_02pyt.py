from tkinter import * #el * es un comodin para importar todo
from tkinter import ttk #libreria
raiz = Tk() #sive para poder usar la libreria anterior
raiz.title("Primera ventana de brayan") #titulo de la ventana
raiz.geometry("520x520") #tamaño de la ventana

boton = ttk.Button(text= "hola wei") #funcion del boton y mensaje
boton.place(x=120, y= 130) #posicion del boton

etiqueta1=ttk.Label(raiz,text="ingrese nombre")
etiqueta1.place(x=120, y=150) 

entrada = ttk.Entry() #caja de texto
entrada.place(x= 120, y = 170,width=200) #width es el ancho de los componentes

raiz.mainloop() #sirve para hacer funcionar la ventana