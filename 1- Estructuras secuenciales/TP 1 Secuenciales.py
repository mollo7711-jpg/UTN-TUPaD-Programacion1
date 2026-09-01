#actividad 1
print("hola mundo!")

#actividad 2
Nombre= input("por favor escriba su nombre:")
print(f"hola {Nombre}!")

#activdad 3
nombre2= input("Por favor escriba solo su primer nombre:")
apellido1= input("Por favor escriba su apellido:")
edad1= input("por favor escriba su edad en numero entero:")
pais1= input("por favor escriba su pais de nacimiento:")
print(f"soy {nombre2} {apellido1},tengo {edad1} años y vivo en {pais1}")

#actividad 5
seg=float(input("Escriba la cantidad de segundos en numero:"))
min= seg/ 3600
print(f"Esos serian {min} horas")

#actividad 6
numult0=float(input("por favor deme un numero(que no este en letras, ejemplo: dies, quince) para multiplicar: "))
print("aquí estaria su tabla:")
print(f"{numult0 }x1 {numult0 }x2 {numult0}x3 {numult0}x4 {numult0}x5 {numult0}x6 {numult0}x7 {numult0}x8 {numult0}x9 {numult0}x10")
print(f" {numult0  * 1}  {numult0 * 2}  {numult0 * 3}  {numult0 * 4}  {numult0 * 5}  {numult0 * 6}  {numult0 * 7}  {numult0 * 8}  {numult0 * 9}  {numult0 * 10} ")

#actividad 7
numero1= int(input("por favor ingrese un nuemero entero que no sea 0:"))
numero2= int(input("por favor ingrese un numero entero que no sea 0:"))
suma= numero1 + numero2
resta= numero1-numero2
multiplicacion= numero1*numero2
division=numero1/numero2
divisionentera=numero1//numero2
print(f"el resultado de sumarlos es{suma},de restarlos es{resta},de multiplicarlos es {multiplicacion} y de dividrlos es {divisionentera}")

#actividad 8
peso= int(input("por favor escriba su peso en numero:"))
altura=float(input("Porfavor escriba su altura en numero:"))
imc= peso// (altura)**2
print(f"su indice de masa muscular es:{imc}")

#actividad 9
tec=int(input("por favor escribe los grados celsius en numero entero:"))
tef= (9 / 5)*tec +32
print(f"serian {tef} grados fahrenheit")

#actividad 10
numero3=float(input("por favor deme el primer numero: "))
numero4=float(input("otro numero mas porfa: "))
numero5=float(input("el tercer numero y listo: "))
resultado1= (numero3 +numero4 +numero5) /3
print(f"el promedio de estos tres numeros seria: {resultado1}")