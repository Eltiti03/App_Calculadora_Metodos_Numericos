#AUTOR: JULIAN ALEXANDER GUTIERREZ MERCADO / MAYO-2024 / ING. DE SISTEMAS - SEXTO SEMESTRE 
#METODOS ITERATIVOS PARA LA SOLUCION DE PROBLEMAS MATEMATICOS APLICADOS (METODOS NUMERICOS)

#PARA INSTALAR LAS LIBRERIAS PRESIONA WIN+R, LUEGO CMD O PRESIONA CTRL+Ñ
# LUEGO DIGITAR LOS SIGUIENTES COMANDOS:

#pip install sympy
#pip install numpy
#pip install matplotlib

#LUEGO YA PUEDE EJECUTAR EL PROGRAMA :)
    

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import math

while True:
    print("X-------------------------------------------------X")
    print("|                 METODOS NUMERICOS               |")
    print("|-------------------------------------------------|")
    print("|1. CALCULO DE RAICES REALES (EC. NO LINEALES)    |")
    print("|2. SOLUCION DE EC. LINEALES                      |")
    print("|3. APROXIMACION FUNCIONAL                        |")
    print("|4. INTEGRACION NUMERICA                          |")
    print("|5. SOLUCION DE E.D.O                             |")
    print("|0. SALIR                                         |")
    print("x-------------------------------------------------x")
    op = int(input("--> "))
    print("")

    i = 0  
    n = 0
    f = []
    d = []
    g = []
    sw = 0
    iteracion = 0
    maxit = 0

    a = 0.0
    b = 0.0
    tol = 0.0
    x = 0.0
    x0 = 0.0
    x1 = 0.0
    x2 = 0.0
    Xm = 0.0
    Xa = 0.0
    Xv = 0.0
    Xv0 = 0.0
    Fxm = 0.0
    Fxi = 0.0
    Fxid = 0.0
    Fxv = 0.0
    Fx0 = 0.0
    Fx1 = 0.0
    E = 0.0
    Fa = 0.0
    Fb = 0.0

    funcion = ""
    result = ""
    funciond = ""

    if op == 1:
        print("")
        while True:
            print("X---------------------------------------------X")
            print("|     METODOS PARA CALCULAR RAICES REALES     |")
            print("|---------------------------------------------|")
            print("|1. METODO BISECCION                          |")
            print("|2. METODO PUNTO FIJO                         |")
            print("|3. METODO DE NEWTON - RAPHSON                |")
            print("|4. METODO DE LA SECANTE                      |")
            print("|5. METODO REGULA-FALSI                       |")
            print("|0. SALIR                                     |")
            print("x---------------------------------------------x")
            op = int(input("--> "))
            print("")

            if op == 1:
                n = int(input("DIGITE EL GRADO DE LA FUNCION "))

                if n >= 0:
                    f = [0] * (n + 1)
                    for i in range(n + 1):
                        f[i] = int(input(f"DIGITE EL COEFICIENTE #{i + 1} X^{i} -> "))
                        funcion += f"({f[i]}X^{i})"

                        if i < n:
                            funcion += " + "

                    print("")
                    print(f"LA FUNCION ES: {funcion}")
                    funcion=""
                    print("")

                    a = float(input("DIGITE EL LIMITE INFERIOR: "))
                    b = float(input("DIGITE EL LIMITE SUPERIOR: "))
                    tol = float(input("DIGITE LA TOLERANCIA "))

                    for i in range(n + 1):
                        Fa += f[i] * math.pow(a, i)
                        Fb += f[i] * math.pow(b, i)

                    print(f"fa = {Fa}")
                    print(f"fb = {Fb}")

                    if Fa * Fb < 0:
                        while sw == 0:
                            Xm = (a + b) / 2
                            E = abs(Xm - Xa)
                            Fxm = 0

                            if E <= tol:
                                sw = 1
                            else:
                                
                                for i in range(n + 1):
                                    Fxm += f[i] * math.pow(Xm, i)
                                if Fxm < 0:
                                    a = Xm
                                else:
                                    b = Xm

                            Xa = Xm
                            iteracion += 1
                            result += f"i = {iteracion}: X ≈ {Xm}\n"
                            
                           
                    else:
                        print("NO EXISTE RAIZ REAL EN ESTE INTERVALO")
                        break
                    print("")
                    print(f"RESULTADOS\n{result}")        
                else:
                    print("ERROR!! EL GRADO DEBE SER MAYOR O IGUAL A 0...")

            elif op == 2:

                    print("")
                    funcion="LA FUNCION ES: (2*x^2)-x-5 = 0 | LA FUNCION DESPEJADA ES: x = sqrt((5+x)/2)" #despejar "G(x)" manualmente y cambiar "F(x)" y "G(x)" aqui si deseas
                    print("")

                    x0 = float(input("DIGITE EL PUNTO FIJO: "))
                    maxit = int(input("DIGITE EL NUMERO MAXIMO DE ITERACIONES: "))
                    tol = float(input("DIGITE LA TOLERANCIA: "))


                    iteracion = 0
                    sw = 0
                    result = ""
                    print("")

                    while iteracion <= maxit and sw == 0:

                        x1 = math.sqrt((5 + x0) / 2) #aqui iria la funcion despejada "G(x)", esta es una funcion que despeje yo manualmente, cambiar si se desea otro resultado
                        E = abs(x1 - x0)
    
                        print(f"-> i = {iteracion}: X = {x1}, Error = {E}")
                        result += f"i = {iteracion}: X ≈ {x1}\n"
    
                        if E <= tol:
                            sw = 1
                        else:
                            x0 = x1
                        iteracion += 1
                    print("")
                    print(f"RESULTADOS\n{result}")

            elif op == 3:
                n = int(input("DIGITE EL GRADO DE LA FUNCION: "))
                if n >= 0:
    
                    x0 = float(input("DIGITE EL VALOR DE X0: "))
                    tol = float(input("DIGITE LA TOLERANCIA: "))

                    iteracion = 0
                    f = [0] * (n + 1)  
                    d = [0] * n        

                    funcion = ""  
                    funciond = "" 
                    sw = 0       
                    result = ""   

                    for i in range(n + 1):
                        f[i] = int(input(f"DIGITE EL COEFICIENTE #{i + 1} X^{i}: "))
                        funcion += f"({f[i]}X^{i})"
                        if i < n:
                            funcion += " + "

                    print("")
                    print(f"LA FUNCION ES: {funcion}")
                    funcion=""
                    print("")

                    for i in range(n):
                        d[i] = f[i + 1] * (i + 1)
                        funciond += f"({d[i]}X^{i})"
                        if i < n - 1:
                            funciond += " + "

                    print(f"LA DERIVADA DE LA FUNCION ES: {funciond}")


                    maxit = int(input("DIGITE EL NUMERO MAXIMO DE ITERACIONES: "))

                    while sw == 0 and iteracion <= maxit:

                        Fxi = 0
                        for i in range(n + 1):
                            Fxi += f[i] * math.pow(x0, i)

                        Fxid = 0
                        for i in range(n):
                            Fxid += d[i] * math.pow(x0, i)

                        x = x0 - (Fxi / Fxid)

                        E = abs(x0 - x)

                        print(f"-> i = {iteracion}: x0 = {x0} | f(x0) = {Fxi} | f'(x0) = {Fxid} | Entonces x = {x}")
                        print(f"-> i = {iteracion}: Error = {E}, Tolerancia = {tol}")
                        print("")

                        result += f"i = {iteracion}: X ≈ {x}\n"

                        if E < tol:
                            sw = 1
                        else:
                            x0 = x
                            iteracion += 1

                    print(f"RESULTADOS\n{result}")

                else:
                    print("ERROR!! EL GRADO DEBE SER MAYOR O IGUAL A 0...")

            elif op == 4:             
                n = int(input("DIGITE EL GRADO DE LA FUNCIÓN: "))
                if n >= 0:
                    x0 = float(input("DIGITE EL VALOR DE X0: "))
                    x1 = float(input("DIGITE EL VALOR DE X1: "))
                    tol = float(input("DIGITE LA TOLERANCIA: "))

                    f = [0] * (n + 1)
                    funcion = ""

                    for i in range(n + 1):
                        f[i] = int(input(f"DIGITE EL COEFICIENTE #{i + 1} X^{i}: "))
                        funcion += f"({f[i]}X^{i})"
                        if i < n:
                            funcion += " + "

                    print("")
                    print(f"LA FUNCION ES: {funcion}")
                    funcion=""
                    print("")

                    maxit = int(input("DIGITE EL NÚMERO MÁXIMO DE ITERACIONES: "))
    
                    iteracion = 0
                    sw = 0
                    result = ""

                    while sw == 0 and iteracion < maxit:
                        Fx0 = 0
                        Fx1 = 0
                        for i in range(n + 1):
                            Fx0 += f[i] * math.pow(x0, i)
                            Fx1 += f[i] * math.pow(x1, i)

                        x2 = x1 - Fx1 * (x1 - x0) / (Fx1 - Fx0)
                        E = abs(x2 - x1)

                        print(f"-> i = {iteracion}: x0 = {x0} | x1 = {x1} | f(x0) = {Fx0} | f(x1) = {Fx1} | x2 = {x2}")
                        print(f"Error = {E}, Tolerancia = {tol}\n")

                        if E < tol:
                            sw = 1
                        else:
                            x0 = x1
                            x1 = x2
                            result += f"i{iteracion}: X ≈ {x1}\n"
                            iteracion += 1

                    print(f"RESULTADO\n{result}")

                else:
                    print("ERROR!! EL GRADO DEBE SER MAYOR O IGUAL A 0...")

            elif op == 5:

                n = int(input("DIGITE EL GRADO DE LA FUNCIÓN: "))
                if n >= 0:
                    f = [0] * (n + 1)
                    funcion = ""

                    for i in range(n + 1):
                        f[i] = int(input(f"DIGITE EL COEFICIENTE #{i + 1} X^{i}: "))
                        funcion += f"({f[i]}X^{i})"
                        if i < n:
                            funcion += " + "

                    print("")
                    print(f"LA FUNCION ES: {funcion}")
                    funcion=""
                    print("")

                    maxit = int(input("DIGITE EL NÚMERO MÁXIMO DE ITERACIONES: "))
                    a = float(input("DIGITE EL LÍMITE INFERIOR: "))
                    b = float(input("DIGITE EL LÍMITE SUPERIOR: "))
                    tol = float(input("DIGITE LA TOLERANCIA: "))
                    print("")

                    iteracion = 0
                    sw = 0
                    Xv = 0
                    result = ""

                    while sw == 0 and iteracion < maxit:
                        Fa = 0
                        Fb = 0

                        for i in range(n + 1):
                            Fa += f[i] * math.pow(a, i)
                            Fb += f[i] * math.pow(b, i)

                        Xv0 = b - ((Fb * (b - a)) / (Fb - Fa))

                        Fxv = 0
                        for i in range(n + 1):
                            Fxv += f[i] * math.pow(Xv0, i)

                        if Fxv < 0:
                            a = Xv0
                            Fa = Fxv
                        else:
                            b = Xv0
                            Fb = Fxv

                        E = abs(Xv0 - Xv)
                        print(f"-> i = {iteracion}: E = {E} y tol = {tol}")

                        if E < tol:
                            sw = 1

                        Xv = Xv0
                        result += f"i{iteracion}: X ≈ {Xv}\n"
                        iteracion += 1

                    print("")
                    print(f"RESULTADOS\n{result}")

                else:
                    print("ERROR!! EL GRADO DEBE SER MAYOR O IGUAL A 0...")

            elif op == 0:
                print("Bye fish!!")
                print("")
                break

            else:
                print("ERROR!! SELECCIONE UNA OPCION DISPONIBLE...")
    elif op == 2:
        print("")
        while True:
            print("X-----------------------------------------X")
            print("|    METODOS PARA SOL. EC. NO LINEALES    |")
            print("|-----------------------------------------|")
            print("|1. ELIMINACION DE GAUSSIANA (ANALITIC)   |")
            print("|2. METODO DE GAUSS-JORDAN (ANALITIC)     |")
            print("|3. METODO DE JACOBI (ITERATIVE)          |")
            print("|4. METODO DE SEIDEL (ITERATIVE)          |")
            print("|0. SALIR                                 |")
            print("x-----------------------------------------x")
            op = int(input("--> "))
            print("")

            if op == 1:

                n = int(input("\tDIGITE NUMERO DE FILAS===>> "))
                m = int(input("\n\tDIGITE NUMERO DE COLUMNAS===>> "))

                A = np.zeros((n + 1, m + 1), dtype=float)

                for i in range(1, n + 1):
                    for j in range(1, m + 1):
                        A[i][j] = float(input(f"\n\tA[{i},{j}]="))

                print("\n\n\t\t* MATRIZ ORIGINAL *\n\n")

                for y in range(1, n + 1):
                    for x in range(1, m + 1):
                        print(f"\t| {A[y][x]} |", end="")
                    print()

                for i in range(1, n + 1):
                    for k in range(i + 1, n + 1):
                        factor = A[k][i] / A[i][i]
                        for j in range(i, m + 1):
                            A[k][j] -= factor * A[i][j]

                    print("\n\n\t\t* MATRIZ DE GAUSS P1 *\n\n")
                    for y in range(1, n + 1):
                        for x in range(1, m + 1):
                            print(f"\t| {A[y][x]} |", end="")
                        print()

                print("\n\t* MATRIZ RESULTANTE DE GAUSS P2*\n\n")
                for y in range(1, n + 1):
                    for x in range(1, m + 1):
                        print(f"\t| {A[y][x]} |", end="")
                    print()
                
                print("")

            elif op == 2:

                n = int(input("\tDIGITE NUMERO DE FILAS===>> "))
                m = int(input("\n\tDIGITE NUMERO DE COLUMNAS===>> "))

                A = np.zeros((n + 1, m + 1), dtype=float)
                B = np.zeros((n + 1, m + 1), dtype=float)

                for i in range(1, n + 1):
                    for j in range(1, m + 1):
                        A[i][j] = float(input(f"\n\tA[{i},{j}]="))

                print("\n\n\t\t* MATRIZ ORIGINAL *\n\n")

                for y in range(1, n + 1):
                    for x in range(1, m + 1):
                        print(f"\t| {A[y][x]} |", end="")
                    print()

                for i in range(1, n + 1):
                    divisor = A[i][i]
                    for j in range(1, m + 1):
                        A[i][j] = A[i][j] / divisor
                    for k in range(1, n + 1):
                        if k != i:
                            pv = (-1) * A[k][i]
                            for j in range(1, m + 1):
                                A[k][j] = pv * A[i][j] + A[k][j]

                    print("\n\n\t\t* MATRIZ DE GAUSS P1 *\n\n")
    
                    for y in range(1, n + 1):
                        for x in range(1, m + 1):
                            print(f"\t| {A[y][x]} |", end="")
                        print()

                print("\n\t* MATRIZ RESULTANTE DE GAUSS P2*\n\n")

                for y in range(1, n + 1):
                    for x in range(1, m + 1):
                        print(f"\t| {A[y][x]} |", end="")
                    print()
    
                print("\n\t* RESULTADO CONJUNTO SOLUCION S *\n")
                for y in range(1, n + 1):
                    print(f"\t| {A[y][-1]} |")

                print("")
            
            elif op == 3:
              try:  
                def metodo_jacobi(A, b, tolerancia, max_iter=2000):
                    n = len(b)
                    x = np.zeros_like(b)
                    for _ in range(max_iter):
                        x_new = np.zeros_like(x)
                        for i in range(n):
                            suma1 = np.dot(A[i, :i], x[:i])
                            suma2 = np.dot(A[i, i+1:], x[i+1:])
                            try:
                                x_new[i] = (b[i] - suma1 - suma2) / A[i, i]
                            except ZeroDivisionError:
                                raise ValueError(f"Elemento A[{i+1}][{i+1}] es cero, lo que lleva a una división por cero.")
                        if np.linalg.norm(x_new - x, ord=np.inf) < tolerancia:
                            return x_new
                        x = x_new
                    raise ValueError("El método de Jacobi no convergió en el número máximo de iteraciones")

                n = int(input("\tDIGITE NUMERO DE FILAS===>> "))
                m = int(input("\n\tDIGITE NUMERO DE COLUMNAS===>> "))

                if n < m:
                    raise ValueError("El número de filas debe ser mayor o igual al número de columnas.")

                A = np.zeros((n, m), dtype=float)

                print("\n\tIngrese los elementos de la matriz A posición por posición:")
                for i in range(n):
                    for j in range(m):
                        A[i][j] = float(input(f"\tElemento A[{i+1}][{j+1}]: "))

                b = np.zeros(n, dtype=float)

                print("\n\tIngrese los elementos del vector b:")
                for i in range(n):
                    b[i] = float(input(f"\tElemento b[{i+1}]: "))

                tolerancia = float(input("\n\tIngrese la tolerancia: "))

                try:
                    resultado = metodo_jacobi(A, b, tolerancia)
                    print("\n\tLa solución es:", resultado)
                except ValueError as e:
                    print(e)

              except ValueError as e:
                print(f"Error: {e}")
              except Exception as e:
                print(f"Ocurrió un error inesperado: {e}")      
                
                print("")
            
            elif op == 4:
                def metodo_gauss_seidel(A, b, tolerancia, max_iter=1000):
                    n = len(b)
                    x = np.zeros_like(b)
                    for _ in range(max_iter):
                        x_new = np.copy(x)
                        for i in range(n):
                            suma1 = np.dot(A[i, :i], x_new[:i])
                            suma2 = np.dot(A[i, i+1:], x[i+1:])
                            try:
                                x_new[i] = (b[i] - suma1 - suma2) / A[i, i]
                            except ZeroDivisionError:
                                raise ValueError(f"Elemento A[{i+1}][{i+1}] es cero, lo que lleva a una división por cero.")
                            if np.isinf(x_new[i]) or np.isnan(x_new[i]):
                                raise ValueError("Los cálculos produjeron valores infinitos o NaN.")
                        if np.linalg.norm(x_new - x, ord=np.inf) < tolerancia:
                            return x_new
                        x = x_new
                    raise ValueError("El método de Gauss-Seidel no convergió en el número máximo de iteraciones")

                n = int(input("\tDIGITE NUMERO DE FILAS===>> "))
                m = int(input("\n\tDIGITE NUMERO DE COLUMNAS===>> "))

                if n < m:
                    raise ValueError("El número de filas debe ser mayor o igual al número de columnas.")

                A = np.zeros((n, m), dtype=float)
                print("\n\tIngrese los elementos de la matriz A posición por posición:")
                for i in range(n):
                    for j in range(m):
                        A[i][j] = float(input(f"\tElemento A[{i+1}][{j+1}]: "))

                b = np.zeros(n, dtype=float)
                print("\n\tIngrese los elementos del vector b:")
                for i in range(n):
                        b[i] = float(input(f"\tElemento b[{i+1}]: "))

                tolerancia = float(input("\n\tIngrese la tolerancia: "))

                try:
                    resultado = metodo_gauss_seidel(A, b, tolerancia)
                    print("\n\tLa solución es:", resultado)
                except ValueError as e:
                    print(f"Error: {e}")
                except Exception as e:
                    print(f"Ocurrió un error inesperado: {e}")
                
                print("")

            elif op == 0:
                print("Bye fish!!")
                print("")
                break

            else:
                print("Opcion no valida... Intente nuevamente") 
                print("")

    elif op == 3:
        print("")
        while True:
            print("X----------------------------------------------X")
            print("|          METODOS DE AJUSTE DE CURVAS         |")
            print("|----------------------------------------------|")
            print("|1. METODO DE APROX. POLINOMIAL SIMPLE         |")
            print("|2. METODO DE APROX. POLINOMIAL DE LAGRANGE    |")
            print("|3. METODO DE APROX. POLINOMIAL DE NEWTON      |")
            print("|0. SALIR                                      |")
            print("x----------------------------------------------x")
            op = int(input("--> "))
            print("")

            if op == 1:

                def polinomio_a_str(polinomio):
                    coeficientes = polinomio.coefficients
                    variable = []
                    for i, coef in enumerate(coeficientes):
                        potencia = len(coeficientes) - i - 1
                        if potencia == 0:
                            variable.append(f"({coef:.2f})")
                        elif potencia == 1:
                            variable.append(f"({coef:.2f}x)")
                        else:
                            variable.append(f"({coef:.2f}x^{potencia})")
                    return " + ".join(variable)               

                try:
                    tabla_puntos = []
                    num_puntos = int(input("Ingrese el número de puntos en la tabla: "))

                    for i in range(num_puntos):
                        x = float(input(f"Ingrese el valor de x del punto {i + 1}: "))
                        y = float(input(f"Ingrese el valor de y del punto {i + 1}: "))
                        tabla_puntos.append((x, y))

                    grado_poly = int(input("Ingrese el grado del poly a ajustar: "))

                    x_vals = [punto[0] for punto in tabla_puntos]
                    y_vals = [punto[1] for punto in tabla_puntos]

                    coef = np.polyfit(x_vals, y_vals, grado_poly)
                    aprox_simple = np.poly1d(coef)

                    polinomio_str = polinomio_a_str(aprox_simple)

                    print(f"El polinomio aproximado es:\n{aprox_simple}")

                    plt.scatter(x_vals, y_vals, color='blue', label='Puntos')

                    x_fit = np.linspace(min(x_vals), max(x_vals), 100)
                    y_fit = aprox_simple(x_fit)

                    plt.plot(x_fit, y_fit, color='red', label='Aprox. Polinomial Simple')

                    plt.xlabel('x')
                    plt.ylabel('y')
                    plt.title("F(x) ≈ "+polinomio_str)
                    plt.legend()
                    plt.grid(True)

                    plt.show()

                except ValueError:
                    print("Error: Ingrese valores numéricos válidos.")
                except Exception as e:
                    print(f"Ocurrió un error: {str(e)}")
                print("")
                
            elif op == 2:

                def polinomio_a_str(polinomio):
                    coeficientes = polinomio.coefficients
                    variable = []
                    for i, coef in enumerate(coeficientes):
                        potencia = len(coeficientes) - i - 1
                        if potencia == 0:
                            variable.append(f"({coef:.2f})")
                        elif potencia == 1:
                            variable.append(f"({coef:.2f}x)")
                        else:
                            variable.append(f"({coef:.2f}x^{potencia})")
                    return " + ".join(variable)


                def construir_polinomio_lagrange(x, y):
                    n = len(x)
                    polinomio = ""

                    for i in range(n):
                        variable = f"{y[i]}"
                        for j in range(n):
                            if i != j:
                                term += f" * (x - {x[j]}) / ({x[i]} - {x[j]})"
                        if i == 0:
                            polinomio += f"{variable}"
                        else:
                            polinomio += f" + {variable}"

                    return polinomio


                def aprox_lagrange(x, y):
    
                    n = len(x)
                    polinomio = np.poly1d([0.0])

                    for i in range(n):
                        term = np.poly1d([1.0])
                        for j in range(n):
                            if i != j:
                                term *= np.poly1d([1.0, -x[j]]) / (x[i] - x[j])
                        polinomio += term * y[i]
    
                    return polinomio

                try:

                    tabla_puntos = []
                    num_puntos = int(input("Ingrese el número de puntos en la tabla: "))

                    for i in range(num_puntos):
                        x = float(input(f"Ingrese el valor de x del punto {i + 1}: "))
                        y = float(input(f"Ingrese el valor de y del punto {i + 1}: "))
                        tabla_puntos.append((x, y))

                    x_vals = [punto[0] for punto in tabla_puntos]
                    y_vals = [punto[1] for punto in tabla_puntos]


                    #polinomio_forma = construir_polinomio_lagrange(x_vals, y_vals)
                    #print(f"La forma del polinomio de Lagrange resultante es:\n{polinomio_forma}")
                    #print("")

                    polinomio_resultante = aprox_lagrange(x_vals, y_vals)
                    print("")

                    print(f"El polinomio de Lagrange resultante es:\n{polinomio_resultante}")

                    x_aprox = np.linspace(min(x_vals), max(x_vals), 100)
                    y_aprox = polinomio_resultante(x_aprox)

                    polinomio_str = polinomio_a_str(polinomio_resultante)

                    plt.scatter(x_vals, y_vals, color='blue', label='Puntos')

                    plt.plot(x_aprox, y_aprox, color='red', label='Aprox. Polinomial de Lagrange')

                    plt.xlabel('x')
                    plt.ylabel('y')
                    plt.title("F(x) ≈ "+polinomio_str)
                    plt.legend()
                    plt.grid(True)

                    plt.show()

                except ValueError:
                    print("Error: Ingrese valores numéricos válidos.")
                except Exception as e:
                    print(f"Ocurrió un error: {str(e)}")
                
                print("")

            elif op == 3:

                def polinomio_a_str(polinomio):
                    coeficientes = polinomio.coefficients
                    variable = []
                    for i, coef in enumerate(coeficientes):
                        potencia = len(coeficientes) - i - 1
                        if potencia == 0:
                            variable.append(f"({coef:.2f})")
                        elif potencia == 1:
                            variable.append(f"({coef:.2f}x)")
                        else:
                            variable.append(f"({coef:.2f}x^{potencia})")
                    return " + ".join(variable)

                def diferencias_divididas(x, y):
                    n = len(y)
                    coef = np.zeros([n, n])
                    coef[:, 0] = y 

                    for j in range(1, n):
                        for i in range(n - j):
                            coef[i][j] = (coef[i+1][j-1] - coef[i][j-1]) / (x[i+j] - x[i])
    
                    return coef[0]  

                def aprox_newton(coef, x_vals):
                    n = len(coef)
                    polinomio = np.poly1d([0.0])  

                    for i in range(n):
                        term = np.poly1d([1.0]) 
                        for j in range(i):
                            term *= np.poly1d([1.0, -x_vals[j]])  
                        polinomio += term * coef[i]  

                    return polinomio

                try:

                    tabla_puntos = []
                    num_puntos = int(input("Ingrese el número de puntos en la tabla: "))

                    for i in range(num_puntos):
                        x = float(input(f"Ingrese el valor de x del punto {i + 1}: "))
                        y = float(input(f"Ingrese el valor de y del punto {i + 1}: "))
                        tabla_puntos.append((x, y))

                    x_vals = [punto[0] for punto in tabla_puntos]
                    y_vals = [punto[1] for punto in tabla_puntos]


                    coeficientes = diferencias_divididas(x_vals, y_vals)

                    polinomio_resultante = aprox_newton(coeficientes, x_vals)

                    print(f"El polinomio de Newton resultante es:\n{polinomio_resultante}")

                    x_interpol = np.linspace(min(x_vals), max(x_vals), 100)
                    y_interpol = polinomio_resultante(x_interpol)

                    polinomio_str = polinomio_a_str(polinomio_resultante)

                    plt.scatter(x_vals, y_vals, color='blue', label='Puntos')

                    plt.plot(x_interpol, y_interpol, color='red', label="Aprox. Polinomial de Newton")

                    plt.xlabel('x')
                    plt.ylabel('y')
                    plt.title("F(x) ≈ "+polinomio_str)
                    plt.legend()
                    plt.grid(True)

                    plt.show()

                except ValueError:
                    print("Error: Ingrese valores numéricos válidos.")
                except Exception as e:
                    print(f"Ocurrió un error: {str(e)}")

                print("")

            elif op == 0:
                print("Bye fish!!")
                print("")
                break

            else:
                print("Opcion no valida... Intente nuevamente") 
                print("")    

    elif op == 4:
        print("")
        while True:
            print("X-----------------------------------------X")
            print("|     METODOS DE INTEGRACION NUMERICA     |")
            print("|-----------------------------------------|")
            print("|1. TRAPEZOIDAL SIMPLE                    |")
            print("|2. TRAPEZOIDAL COMPUESTO                 |")
            print("|3. SIMPSON SIMPLE                        |")
            print("|4. SIMPSON 3/8                           |")
            print("|5. SIMPSON COMPUESTO                     |")
            print("|0. SALIR                                 |")
            print("x-----------------------------------------x")
            op = int(input("--> "))
            print("")

            if op == 1:
                print("M.T.S")
                print("")
                n = int(input("Digite el grado de la funcion: ")) 
                f = []
        
                for i in range(n + 1): 
                    num = int(input(f'Coef {i}: '))
                    f.append(num)
        
                a = float(input("Digite el limite inferior: "))
                b = float(input("Digite el limite superior: "))

                FA = 0
                FB = 0
                for i in range(n + 1):
                    FA = FA + f[i] * a ** i
                    FB = FB + f[i] * b ** i

                H = b - a
                I = (FA + FB) * H / 2
                print("")
                print(f'X- El area es: {I}')
                print("")

            elif op == 2:
                print("M.T.C")
                print("")
                n = int(input("Digite el grado funcion: ")) 
                f, x, Fx = [], [], []
                for i in range(n + 1): 
                    num = int(input(f'Coef {i}: '))
                    f.append(num)

                a = float(input("Digite el limite inferior: "))
                b = float(input("Digite el limite superior: "))
                N = int(input("Digite el numero de subintervalos: "))

                H = b - a
                h = H / N

                FA = 0
                FB = 0
                FX = 0
                suma = 0

                for i in range(n + 1):
                    FA = FA + f[i] * (a ** i)
                    FB = FB + f[i] * (b ** i)

                for i in range(1, N):
                    valor = a + (i * h)
                    x.append(valor)

                for j in range(len(x)):
                    for i in range(n + 1):
                        FX = FX + f[i] * x[j] ** i
                    Fx.append(FX)
                    FX = 0

                area = (h / 2) * (FA + (2 * sum(Fx)) + FB)

                print("")  
                print(f'X- El area es: {area}')
                print("")

            elif op == 3:
                print("M.S.S")
                print("")
                n = int(input("Digite el grado funcion: "))
                f = []

                for i in range(n + 1): 
                    num = float(input(f'Coef {i}: '))
                    f.append(num)

                a = float(input("Digite el limite inferior: "))
                b = float(input("Digite el limite superior: "))

                H = b - a

                FA, FB, Fxm = 0, 0, 0
                for i in range(n + 1):
                    FA = FA + f[i] * (a ** i)
                    FB = FB + f[i] * (b ** i)

                xm = a + (H / 2)

                for i in range(n + 1):
                    Fxm = Fxm + f[i] * xm ** i

                print("-> ", FA)
                print("-> ", FB)
                print("-> ", Fxm)

                area = (H / 6) * (FA + (4 * Fxm) + FB)

                print("")
                print(f'X- El area es: {area}')
                print("") 

            elif op == 4:
                print("M.S.3/8")
                print("")
                n = int(input("Digite el grado funcion: ")) 
                f = []

                for i in range(n + 1): 
                    num = int(input(f'Coef {i}: '))
                    f.append(num)

                a = int(input("Digite el limite inferior: "))
                b = int(input("Digite el limite superior: "))

                H = b - a
                h = H / 3

                x1 = a + h
                x2 = a + 2 * h

                FA, FB, Fxm, Fx1, Fx2 = 0, 0, 0, 0, 0

                for i in range(n + 1):
                    FA = FA + f[i] * (a ** i)
                    FB = FB + f[i] * (b ** i)
                    Fx1 = Fx1 + f[i] * (x1 ** i)
                    Fx2 = Fx2 + f[i] * (x2 ** i)

                area = ((3 / 8) * h) * (FA + (3 * Fx1) + (3 * Fx2) + FB)

                print("")
                print(f'X- El area es: {area}')
                print("")

            elif op == 5:
                print("M.S.C")
                print("")
                n = int(input("Digite el grado funcion: ")) 
                f, x, Fx = [], [], []
        
                for i in range(n + 1):
                    num = int(input(f'Coef {i}: '))
                    f.append(num)

                a = float(input("Digite el limite inferior: "))
                b = float(input("Digite el limite superior: "))
                N = int(input("Digite numero de subintervalos: "))

                H = b - a
                h = H / N

                FA = 0
                FB = 0
                FX = 0
                sumaPar = 0
                sumaImpar = 0

                for i in range(n + 1): 
                    FA = FA + f[i] * (a ** i)
                    FB = FB + f[i] * (b ** i)

                for i in range(1, N): 
                    valor = a + (i * h)
                    x.append(valor)

                for j in range(len(x)): 
                    for i in range(n + 1):
                        FX = FX + f[i] * x[j] ** i
                    Fx.append(FX)
                    FX = 0

                for i in range(len(Fx)):
                    if i % 2 == 0:
                        sumaPar = sumaPar + Fx[i]
                    else:
                        sumaImpar = sumaImpar + Fx[i]

                area = (h / 3) * (FA + (4 * sumaPar) + (2 * sumaImpar) + FB)

                print("")
                print(f'X- El area es: {area}')
                print("")

            elif op == 0:
                print("Bye fish!!")
                print("")
                break

            else:
                print("Opcion no valida... Intente nuevamente") 
                print("") 

    elif op == 5:
        def crear_func(dy_dx):
            def ecuacion_diferencial(x, y):
                return eval(dy_dx)
            return ecuacion_diferencial

        def metodo_euler(ecuacion_diferencial, y0, n, intervalo):
            paso = (intervalo[1] - intervalo[0]) / n
            x = intervalo[0]
            y = y0

            for i in range(n):
                y = y + paso * ecuacion_diferencial(x, y)
                x = x + paso
                
                print("x(", i, ") = ", x, " ---> y(", i, ") = ", y)

            return y

        def taylor(ecuacion_diferencial, derivada_y, y0, n, intervalo):
            paso = (intervalo[1] - intervalo[0]) / n
            x = intervalo[0]
            y = y0

            for i in range(n):
                y = y + paso * ecuacion_diferencial(x, y) + (derivada_y(x, y) * paso ** 2) / 2
                x = x + paso

                print("x(", i, ") = ", x, " ---> y(", i, ") = ", y)

            return y

        def runge_kutta_4(ecuacion_diferencial, y0, n, intervalo):
            paso = (intervalo[1] - intervalo[0]) / n
            x = intervalo[0]
            y = y0

            for i in range(n):
                k1 = paso * ecuacion_diferencial(x, y)
                k2 = paso * ecuacion_diferencial(x + 0.5 * paso, y + 0.5 * k1)
                k3 = paso * ecuacion_diferencial(x + 0.5 * paso, y + 0.5 * k2)
                k4 = paso * ecuacion_diferencial(x + paso, y + k3)

                y = y + (1.0 / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
                x = x + paso

                print("i(", i, ") | X = ", x, " | y(", i, ") = ", y)

            return y

        def obtener_derivada(funcion_str):
            x, y = sp.symbols('x y')
            funcion = eval(funcion_str)
            derivada = sp.diff(funcion, x) + sp.diff(funcion, y) * funcion
            print(f"La derivada (MOÑO) es: {derivada}")  
            return sp.lambdify((x, y), derivada, 'numpy')


        while True:
            print("X-----------------------------------------X")
            print("|         METODOS DE SOL. DE EDO          |")
            print("|-----------------------------------------|")
            print("|1. EULER                                 |")
            print("|2. TAYLOR                                |")
            print("|3. RUNGE - KUTTA                         |")
            print("|0. SALIR                                 |")
            print("x-----------------------------------------x")
            op = int(input("--> "))
            print("")
            if op == 1:
                try:
                    ecuacion_str = input("Ingrese la ecuación diferencial en términos de 'x' e 'y': ")
                    y0 = float(input("Ingrese el valor de (y0): "))
                    numero_pasos = int(input("Ingrese el número de pasos (n): "))
                    limite_intervalo = [float(input("Ingrese el límite inferior del intervalo: ")), float(input("Ingrese el límite superior del intervalo: "))]
                    print("")
                    ecuacion = crear_func(ecuacion_str)
                    resultado = metodo_euler(ecuacion, y0, numero_pasos, limite_intervalo)
                    print("")
                    print(f"El resultado es: {resultado}")

                except ValueError:
                    print("Error: Ingrese valores numéricos válidos.")
                except Exception as e:
                    print(f"Ocurrió un error: {str(e)}")

            elif op == 2:
                try:
                    ecuacion_str = input("Ingrese la ecuación diferencial en términos de 'x' e 'y': ")
                    y0 = float(input("Ingrese el valor inicial de 'y' (y0): "))
                    numero_pasos = int(input("Ingrese el número de pasos (n): "))
                    limite_intervalo = [float(input("Ingrese el límite inferior del intervalo: ")), float(input("Ingrese el límite superior del intervalo: "))]
                    print("")
                    ecuacion = crear_func(ecuacion_str)
                    derivada = obtener_derivada(ecuacion_str)
                    resultado = taylor(ecuacion, derivada, y0, numero_pasos, limite_intervalo)
                    print("")
                    print(f"El resultado es: {resultado}")

                except ValueError:
                    print("Error: Ingrese valores numéricos válidos.")
                except Exception as e:
                    print(f"Ocurrió un error: {str(e)}")


            elif op == 3:
                try:
                    ecuacion_str = input("Ingrese la ecuación diferencial en términos de 'x' e 'y': ")
                    y0 = float(input("Ingrese el valor de (y0): "))
                    numero_pasos = int(input("Ingrese el número de pasos (n): "))
                    limite_intervalo = [float(input("Ingrese el límite inferior del intervalo: ")), float(input("Ingrese el límite superior del intervalo: "))]

                    print("")
                    def ecuacion_diferencial(x, y):
                        return eval(ecuacion_str)

                    resultado = runge_kutta_4(ecuacion_diferencial, y0, numero_pasos, limite_intervalo)
                    print("")
                    print(f"El resultado es: {resultado}")

                except ValueError:
                    print("Error: Ingrese valores numéricos válidos.")
                except Exception as e:
                    print(f"Ocurrió un error: {str(e)}")


            elif op == 0:
                print("Bye fish!!")
                break
            else:
                print("Opción inválida. Por favor, elija una opción válida del menú.")
                
    elif op == 0:
        print("Bye fish!!")
        print("")
        break

    else:
        print("Opcion no valida... Intente nuevamente") 
        print("") 
