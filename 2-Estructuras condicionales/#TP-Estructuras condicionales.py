#TP-Estructuras condicionales
#Actividad 1
pido_edad_act_1=input("Por favor ingrese su edad: ")
while not pido_edad_act_1.isdigit() or int(pido_edad_act_1)<0 or int(pido_edad_act_1)>100:
    pido_edad_act_1=input("ERROR\N Ingrese su edad(en numeros): ")
if int(pido_edad_act_1)>18:#si el numero ingresado es mayor a 18 imprime lo siguiente 
    print("Usted es mayor de edad")
else : #si no es mayor de 18 muestra lo siguiente
    print("Usted no es mayor de edad")
#Actividad 2 
nota_alumno_act_2=input("Por favor digame su nota: ")
while not nota_alumno_act_2.isdigit():
    nota_alumno_act_2=input("Por favor digamela en numero entero: ")
if int(nota_alumno_act_2)>=6:#si la nnota es mayor o igual a 6 mustra aprobado
    print("Estas aprobado")
else :#si no muestra desaprobado
    print("Estas desaprobado")
#Actividad 3
numero_par_act_3=input("Por favor ingrese  un numero par: ")
if int(numero_par_act_3)%2==0:#si el resto es 0 significa que es par
    print("ha ingresado un numero par")
elif int(numero_par_act_3)%2!=0:#si es otro numero es inpar
    print("ingrese un numero que sea par")

#Actividad 4
categoria_edad_persona=input("Por favor ingrese su edad en numeros: ")
while not categoria_edad_persona.isdigit or int(categoria_edad_persona)<0 or int (categoria_edad_persona)>100:
    categoria_edad_persona=input("Ingrese una edad viable(solo en numeros entero): ")
#dependiendo de su edad entrara en las sigientes categorias
categoria_edad_persona=int(categoria_edad_persona)
if categoria_edad_persona <12:
    print("niño")
elif 12<= categoria_edad_persona<18:
    print("Adolecente")
elif 18<=categoria_edad_persona<30:
    print("Adulto joven")
elif 30 <=categoria_edad_persona:
    print("Adulto")

#Actividad 5 
contraseña_act_5=input("Por favor ingrese una contraseña de entre 8 y 14 caracteres: ")
if 8<= len(contraseña_act_5)<=14:#si tiene entre 8 y 14 caracteres imprimira
    print ("Contraseña correcta")
else :
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

#Actividad 6
consumo_electrico_act_6=int(input("Por favor ingrese el numero de kilovatios que comsume: "))
if consumo_electrico_act_6<150:#si tiene un consumo menor a 150
    print("Consumo bajo")
elif 150<=consumo_electrico_act_6<=300:#si tienen un consumo entre 150 y 300
    print("Consumo medio")
elif consumo_electrico_act_6>300:#si tiene un consumo de mas 300
    print("Consumo Alto")
    if consumo_electrico_act_6>500:#si su comsumo es mas de 500 imprime 
        print("Considere medidas de ahorro energetico")

#Actividad 7
frase_exclamacion_act_7=input("Por favor ingrese una frase: ")

if frase_exclamacion_act_7[-1] in "aeiouAEIUO":#si la palabra termina con vocal imprime un ! al final
    print(f"{frase_exclamacion_act_7}!")
else :
    print(frase_exclamacion_act_7)

#Actividad 8

cabiar_nombre_act_8=input("Por favor ingrese su nombre: ")
while not cabiar_nombre_act_8 .isalpha():
    cabiar_nombre_act_8=input("Por favor ingrese su nombre: ")
print("Que desea hacer con el:\n1-Pasarlo a mayusculas\n2-Pasarlo a minusculas\n3-Poner la primera letra en mayuscula")
num_accion_act_8=input("Ingrese el numero de la accion a tomar: ")
while not num_accion_act_8.isdigit() or int(num_accion_act_8) < 1 or int(num_accion_act_8) > 3:
    num_accion_act_8=input("Ingrese el numero de la accion a tomar: ")
if num_accion_act_8=="1":#1-Pasarlo a mayusculas
    cabiar_nombre_act_8=cabiar_nombre_act_8.upper()
    print(cabiar_nombre_act_8)
elif num_accion_act_8=="2":#2-Pasarlo a minusculas
    cabiar_nombre_act_8=cabiar_nombre_act_8.lower()
    print(cabiar_nombre_act_8)
elif num_accion_act_8=="3":#3-Poner la primera letra en mayuscula
    cabiar_nombre_act_8=cabiar_nombre_act_8.title()
    print(cabiar_nombre_act_8)

#Actividad 9
magnitud_terremoto=float(input("Por favor ingrese la magnitud del terremoto: "))
#Dependiendo de lo ingresado en magnitud_terremoto imprimira el mensaje
if magnitud_terremoto<3:#imperceptible
    print("Muy leve")
elif magnitud_terremoto>=3 or magnitud_terremoto<4:#ligeramente perceptible
    print("Leve")
elif magnitud_terremoto>=4 or magnitud_terremoto<5:#
    print("Moderado")
elif magnitud_terremoto>=5 or magnitud_terremoto<6:
    print("Fuerte")
elif magnitud_terremoto>=6 or magnitud_terremoto<7:
    print("Muy Fuerte")
elif  magnitud_terremoto>=7:
    print("Extremo")

#Actividad 10

hemisferio_act_10=input("Por favor ingrese el hemisferio en el que esta (S/N): ").upper()
while hemisferio_act_10 !="N" and hemisferio_act_10!="S":
    hemisferio_act_10=input("Por favor ingrese el hemisferio en el que esta (S/N): ").upper()
dia_act_10=input("Ingrese el dia del que busque: ")
while not dia_act_10.isalpha() or 1>int(dia_act_10)>31:
    dia_act_10=input("Ingrese el dia del que busque(Del 1 al 31): ")
dia_act_10=int(dia_act_10)
mes_act_10=input("Por favor ingres el mes del año(En numeros) ")
while not mes_act_10.isdigit() or int(mes_act_10)<1 or int(mes_act_10)>31:
    mes_act_10=input("Por favor ingres el mes del año(En numeros) ")
mes_act_10=int(mes_act_10)
if hemisferio_act_10 =="S":
    if (mes_act_10==12 and dia_act_10>=21)or(mes_act_10 in(1,2))or(mes_act_10==3 and dia_act_10<=20):
        print("Verano") 
    elif(mes_act_10==3 and dia_act_10>=21)or(mes_act_10 in(4,5))or(mes_act_10==6 and dia_act_10<=20):
        print("Otoño")
    elif (mes_act_10==6 and dia_act_10>=21)or (mes_act_10 in(7,8))or (mes_act_10==9 and dia_act_10<=20):
        print("Invierno")
    elif (mes_act_10==9 and dia_act_10>=21)or (mes_act_10 in (10,11))or (mes_act_10==12 and dia_act_10<=20):
        print("Primavera")
if hemisferio_act_10 =="N":
    if (mes_act_10==12 and dia_act_10>=21)or(mes_act_10 in(1,2))or(mes_act_10==3 and dia_act_10<=20):
        print("Invierno")
    elif(mes_act_10==3 and dia_act_10>=21)or(mes_act_10 in(4,5))or(mes_act_10==6 and dia_act_10<=20):
        print("Primavera")
    elif (mes_act_10==6 and dia_act_10>=21)or (mes_act_10 in(7,8))or (mes_act_10==9 and dia_act_10<=20):
        print("Verano")
    elif (mes_act_10==9 and dia_act_10>=21)or (mes_act_10 in (10,11))or (mes_act_10==12 and dia_act_10<=20):
        print("Otoño")