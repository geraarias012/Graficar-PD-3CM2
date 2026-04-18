import matplotlib.pyplot as plt


def graficarPastel(a,b,c,d,e,f,g,h,i,j):
        explode = (a,b,c,d,e)
        etiqueta=f,g,h,i,j 
        plt.pie(explode,labels=etiqueta)
        plt.axis('equal')
        plt.show()

def graficarBarras(a,b,c,d,e,f,g,h,i,j):
        x   =   [a, b, c, d, e]
        y   =   [f, g, h, i, j]
        plt.barh(x, y)
        plt.show()

def graficarArea(a,b,c,d,e,f,g,h,i,j):
        x   =   [a, b, c, d, e]
        y   =   [f, g, h, i, j]
        fig, ax = plt.subplots()
        ax.fill_between(x,y)
        plt.show()