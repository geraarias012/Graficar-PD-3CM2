resta= lambda a,b:f'{a}-{b}={a-b}'

concatNom = lambda nombre1, apellido1, apellido2: print(f'Su nombre es: {nombre1} {apellido1} {apellido2}')
    
sqrt = lambda x: f'La raiz cuadrada de {x} es {x**(0.5)}'

num_min = lambda a0, a1, a2, a3, a4: f'El numero mas pequeño entre {a0}, {a1}, {a2}, {a3}, {a4} es: {min(a0, a1, a2, a3, a4)}'

porcentaje = lambda a0, a1: f'El {a1} % de {a0} es: {a0*a1*.01}'