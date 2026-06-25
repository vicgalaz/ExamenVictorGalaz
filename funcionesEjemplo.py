def nombreFuncion():
    # instrucciones
    pass;

# Existen 4 tipos de funciones
# Función sin parametros y sin retorno
# Función sin parametros y con retorno
# Función con parametros y sin retorno
# Función con parametros y con retorno

# Función sin parametros y sin retorno
def saludar():
    contador = 1;
    print(f"Hola Amigo! {contador}");
    contador += 1;

#Llamar la función
"""
saludar();
saludar();
saludar();
saludar();
saludar();
"""

def suma():
    num1 = int(input("Ingrese el numero 1: "));
    num2 = int(input("Ingrese el numero 2: "));
    print(f"El resultado de la suma es {num1 + num2}");

#suma();

# Función sin parametros y con retorno
def potencia():
    num = int(input("Ingrese un numero para calcular la potencia al cuadrado: "));
    potencia = num ** 2;
    return potencia;

#print(f"El resultado de la potencia es {potencia()}");


def resta():
    num1 = int(input("Ingrese el numero 1: "));
    num2 = int(input("Ingrese el numero 2: "));
    return num1, num2, num1 - num2;

#numero1, numero2, resultado = resta();
#print(f"{numero1} - {numero2} = {resultado}");

# Funcion sin parametros y sin retorno
def ventas():
    venta = int(input("Ingrese una venta: "));
    print(venta);

#ventas();


# Funcion sin parametros y con retorno
def ventas2():
    venta = int(input("Ingrese una venta: "));
    return venta;

#print(ventas2());

# Calcular el iva
#print(f"El iva con la función sin parametros y con retorno: {ventas2() * 0.19:.1f}");
#print(f"El iva con la función sin parametros y sin retorno: {ventas() * 0.19:.1f}");

# Función con parametros y sin retorno
