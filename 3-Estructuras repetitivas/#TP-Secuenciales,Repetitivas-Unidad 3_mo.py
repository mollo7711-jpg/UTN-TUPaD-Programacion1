#TP-Secuenciales,Repetitivas-Unidad 3_mollo

#Actividad 1
Nombre_cliente_act_1=input("Por favor clente, ingrese su nombre: ")
while not Nombre_cliente_act_1.isalpha() or Nombre_cliente_act_1==" ":#mientras que no tenga numeros y no este vacio continuara 
    Nombre_cliente_act_1=input("Por favor clente, ingrese su nombre: ")
num_cant_act_1=input("Por favor ingrese la cantidad de productos a comprar: ")
while not num_cant_act_1.isdigit() or int(num_cant_act_1)<=0 :#valida el numero sea entero
    num_cant_act_1=input("Por favor ingrese la cantidad de productos a comprar: ")
num_cant_act_1=int(num_cant_act_1)
Total_sin_descuento_act_1=0#
Total_con_descuento_act_1=0
for x in range(1,num_cant_act_1+1):#inicia el for con la cantidad dada en "num_cant_act_1" 
    precio_produc_act_1=input(f"Por favor, ingrese el precio del producto {x}: ")#pregunta el precio del producto
    while not precio_produc_act_1.isdigit() or int(precio_produc_act_1)<=0:#valida que sea un numero entero mayor que 0
        precio_produc_act_1=input(f"ERROR: Por favor, ingrese el precio del producto {x} en numero entero: ")
    descuento_producto_act_1=input(f"Digame si el Precio del Producto {x} tiene descuento (S / N): ").upper()#pregunta si hay descuento y pone la rta en Mayuscula
    while descuento_producto_act_1 != "S" and descuento_producto_act_1!="N":#valida si ingreso una rta viable
        descuento_producto_act_1=input(f"Digame si el Precio del Producto {x} tiene descuento (solo se acepta S / N como respuesta): ").upper()
    precio_produc_act_1=int(precio_produc_act_1)#pasa el precio a numero(int)

    if descuento_producto_act_1=="S":#si tiene descuento 
        precio_con_descuento_act_1=precio_produc_act_1*(0.9)#se saca el 10% y se suma 
        Total_con_descuento_act_1=Total_con_descuento_act_1+precio_con_descuento_act_1
    elif descuento_producto_act_1=="N":#si no tiene se suma sin descuento
        Total_con_descuento_act_1=Total_con_descuento_act_1+precio_produc_act_1
    Total_sin_descuento_act_1+=precio_produc_act_1#el total es mejor hacerlo al final ya que no necesita cambios
    print(f"Producto {x} Precio: {precio_produc_act_1} Descuento: {descuento_producto_act_1}")
print(f"Precio Total: {Total_sin_descuento_act_1}")
print(f"Precio con descuento: {Total_con_descuento_act_1}")
promedio_produc_act_1=Total_sin_descuento_act_1 /num_cant_act_1#Se promedia el resultado y lo muestra
print(f"El Precio promedio de los productos es de: {promedio_produc_act_1:.2f}")
ahorro_act_1=Total_sin_descuento_act_1-Total_con_descuento_act_1#se resta el resultado sin descuento con el que tiene para mostrar cunato ahorro
print(f"Ahorro: {ahorro_act_1}")

#Actividad 2
usuario_act_2="alumno"
clave_correcta_act_2="python123"
contraseña_correcta_act_2=False
max_intentos_act_2=0
ingreso_u_act_2=input("Por favor Ingrese el nombre del usuario: ")
ingreso_c_act_2=input("Por favor Ingrese la contraseña del usuario: ")
while ingreso_u_act_2 != usuario_act_2 or ingreso_c_act_2 !=clave_correcta_act_2:#si alguno de los 2 esta mal 
    print("Verifiación invalida, intentelo de nuevo")
    max_intentos_act_2+=1#suma 1 a los intentos 
    print(f"Intentos maximos: {max_intentos_act_2} de 3")
    ingreso_u_act_2=input("Por favor Ingrese el nombre del usuario: ")
    ingreso_c_act_2=input("Por favor Ingrese la contraseña del usuario: ")
    if max_intentos_act_2 >=3:#si llega a 3 o mas termina
        print("Se a alcanzado el numero maximo de intentos fallidos\nSeccion cerrada")
        break
if ingreso_u_act_2 == usuario_act_2 and ingreso_c_act_2 ==clave_correcta_act_2:
    contraseña_correcta_act_2=True
while contraseña_correcta_act_2==True:
    print(f"Hola {usuario_act_2}, Que deseas hacer:")
    print("1. Ver estado de inscripción\n2. Cambiar clave\n3. Mostrar mensaje motivacional\n4. Salir")
    accion_act_2=input("Ingrese un numero entre el 1 y el 4: ")
    while not accion_act_2.isdigit() or int(accion_act_2) > 4 or int(accion_act_2) < 1:#valida que sea un digito entre el 1 y el 4
        accion_act_2 = input("ERROR:\nIngrese un numero entre el 1 y el 4: ")
    if accion_act_2=="1":
        print("Estado de la inscripción: Inscripto")
    elif accion_act_2=="2":#cambiar clave
        cambio_contraseña_act_2=False
        while cambio_contraseña_act_2==False:
            nueva_c_act_2=input("Por favor ingrese la nueva contraseña: ")
            while len(nueva_c_act_2)<6:#valida que tenga al menos 6 letras
                nueva_c_act_2=input("Por favor ingrese la nueva contraseña(Minimo 6 letras): ")
            verificacion_c_act_2=input("verifique la nueva contraseña: ")
            if nueva_c_act_2==verificacion_c_act_2:#Continua hasta que ambos sean iguales
                print(f"Verificacion correcta\nLa nueva comtraseña es: {nueva_c_act_2}")
                cambio_contraseña_act_2=True
            else :
                print("ERROR:Verificacion invalida\nIntentelo de nuevo")
    elif accion_act_2=="3":#mostrar mensaje mot
        print("Si no salió bien a la primera, llámalo versión 1.0")
        print("Dale que vos podes hacerlo mejor que ayer")
    elif accion_act_2=="4":#salir
        print(f"Seccion Cerrada\nQue Tengas un Buen dia ")

#Actividad 3
l_turno_1=""
l_turno_2=""
l_turno_3=""
l_turno_4=""

m_turno_1=""
m_turno_2=""
m_turno_3=""
operador_nombre_act_3=input("Por favor deme el nombre del operador: ")
while not operador_nombre_act_3.isalpha():
    operador_nombre_act_3=input("Por favor deme el nombre del operador: ")
cerrar_seccion_act_3=False
while cerrar_seccion_act_3==False:#mientras que no eliga 5 no se cierra
    print(f"Hola {operador_nombre_act_3}, que deseas hacer:\n1-Reservar Turno\n2-Cancelar Turno\n3-Ver agenda del dia\n4-Ver resumen general\n5-Cerrar Seccion")
    operador_accion_act_3=input("Eliga el numero de la accion(Del 1 al 5): ")
    while not operador_accion_act_3.isdigit() or int(operador_accion_act_3)<1 or int(operador_accion_act_3)>5:
        operador_accion_act_3=input("Eliga el numero de la accion(Del 1 al 5): ")
    if operador_accion_act_3=="1":#Reservar turno
        L_o_M=input("Por favor eliga un dia (1 para Lunes y 2 para el martes): ")
        while L_o_M !="1" and L_o_M!="2":
            L_o_M=input("Por favor eliga un dia (1 para Lunes y 2 para el martes): ")
        nom_paciente=input("Por favor deme el nombre del paciente: ")
        while not nom_paciente.isalpha():
            nom_paciente=input("Por favor deme el nombre del paciente: ")
        tiene_turno=False
        if nom_paciente==l_turno_1 or nom_paciente==l_turno_2 or nom_paciente==l_turno_3 or nom_paciente==l_turno_4:
            tiene_turno=True
        elif nom_paciente==m_turno_1 or nom_paciente==m_turno_2 or nom_paciente==m_turno_3:
            tiene_turno=True
        if tiene_turno==True:
            print("El paciente ya tiene un turno")
        if tiene_turno==False and L_o_M=="1":
            if l_turno_1=="":
                l_turno_1=nom_paciente
                print("Usted a reservado el dia Lunes, Turno 1")
            elif l_turno_2=="":
                l_turno_2=nom_paciente
                print("Usted a reservado el dia Lunes, Turno 2")
            elif l_turno_3=="":
                l_turno_3=nom_paciente
                print("Usted a reservado el dia Lunes, Turno 3")
            elif l_turno_4=="":
                l_turno_4=nom_paciente
                print("Usted a reservado el dia Lunes, Turno 4")
            else :
                print("No hay turnos disponibles para el dia Lunes")
        elif tiene_turno==False and L_o_M=="2":
            if m_turno_1=="":
                m_turno_1=nom_paciente
                print("Usted a reservado el dia Martes, Turno 1")
            elif m_turno_2=="":
                m_turno_2=nom_paciente
                print("Usted a reservado el dia Martes, Turno 2")
            elif m_turno_3=="":
                m_turno_3=nom_paciente
                print("Usted a reservado el dia Martes, Turno 3")
        else :
             print("No hay turnos disponibles para el dia Martes")

    elif operador_accion_act_3=="2":#Cancelar turno
        nom_cancel_t=input("Porfavor ingrese el nombre del paciente a cancelar: ")#ingresa el nombre del paciente que quiere cancelar el turno
        while not nom_cancel_t.isalpha():
            nom_cancel_t=input("Porfavor ingrese el nombre del paciente a cancelar: ")
        if l_turno_1==nom_cancel_t:#recorrera a todos los turnos del lunes hasta encontrarlo
            l_turno_1=""
            print("Has cancelado tu cita del Lunes con el turno 1")
        elif l_turno_2==nom_cancel_t:
            l_turno_2=""
            print("Has cancelado tu cita del Lunes con el turno 2")
        elif l_turno_3==nom_cancel_t:
            l_turno_3=""
            print("Has cancelado tu cita del Lunes con el turno 3")
        elif l_turno_4==nom_cancel_t:
            l_turno_4=""
            print("Has cancelado tu cita del Lunes con el turno 4")

        elif m_turno_1==nom_cancel_t:#recorrera a todos los turnos del Martes hasta encontrarlo
            m_turno_1=""
            print("Has cancelado tu cita del Martes con el turno 1")
        elif m_turno_2==nom_cancel_t:
            m_turno_2=""
            print("Has cancelado tu cita del Martes con el turno 2")
        elif m_turno_3==nom_cancel_t:
            m_turno_3=""
            print("Has cancelado tu cita del Martes con el turno 3")
        else :#Si no lo encuentra, avisara
            print("El nombre ingresado no tiene un turno")
    elif operador_accion_act_3=="3":#Ver agenda del dia
        ver_agen_dia=input("Por favor ingrese el numero del dia qu desea ver(1=Lunes 2=Martes): ")
        while ver_agen_dia!="1" and ver_agen_dia!="2":
            ver_agen_dia=input("Por favor ingrese el numero del dia qu desea ver(1=Lunes 2=Martes): ")
        if ver_agen_dia=="1":#Mustra la agenda del lunes
            print("Agenda Lunes:")
            if l_turno_1=="":#Si esta el turno vacio mostrara: esta libre
                print("Paciente del turno 1: esta libre")
            else :#si no muestra el nombre del paciente
                print(f"Paciente del turno 1: {l_turno_1}")
            if l_turno_2=="":
                print("Paciente del turno 2: esta libre")
            else :
                print(f"Paciente del turno 2: {l_turno_2}")
            if l_turno_3=="":
                print("Paciente del turno 3: esta libre")
            else :
                print(f"Paciente del turno 3: {l_turno_3}")
            if l_turno_4=="":
                print("esta libre")
            else :
                print(f"Paciente del turno 4: {l_turno_4}")
        elif ver_agen_dia=="2":#mestra la agenda del martes
            print("Ver agenda Martes:")
            if m_turno_1=="":
                print("esta libre")
            else:
                print(f"Paciente del turno 1: {m_turno_1}")
            if m_turno_2=="":
                print("esta libre")
            else:
                print(f"Paciente del turno 2: {m_turno_2}")
            if m_turno_3=="":
                print("esta libre")
            else:
                print(f"Paciente del turno 3: {m_turno_3}")
    elif operador_accion_act_3=="4":#Resumen general
        total_L_act_3=0
        total_M_act_3=0
        #suma todos los turnos llenos del lunes
        if l_turno_1!="":
            total_L+=1
        elif l_turno_2!="":
            total_L+=1
        elif l_turno_3!="":
            total_L+=1
        elif l_turno_4!="":
            total_L+=1
        #Suma todos los turnos llenos del martes
        if m_turno_1!="":
            total_M+=1
        elif m_turno_2!="":
            total_M+=1
        elif m_turno_3:
            total_M+=1
        print(f"Lunes tuvo una cantidad de {total_L} pacientes ")
        print(f"Martes tuvo una cantidad de {total_M} pacientes ")
        if total_L>total_M:#si el lunes tiene mas turnos llenos
            print(f"El dia con mas turnos fue el Lunes con {total_L} pacientes")
        elif total_M>total_L:#si el martes tiene mas turnos llenos
            print(f"El dia con mas turnos fue el Martes con {total_M} pacientes")
        else:#si tienen lo mismo
            print(f"Hubo un empate con {total_M} en ambos dias")
    elif operador_accion_act_3=="5":#Cerrar sección
            print("Seccion Cerrada\nHasta luego")
            cerrar_seccion_act_3=True

#Actividad 4
energia=100
tiempo=12
alarma=False
cerraduras_abiertas=0
codigo_parcial=""
forzar_seguidas=0

nombre_espia_ac_4=input("Por favor deme su nombre de espia: ")
while not nombre_espia_ac_4.isalpha():
    nombre_espia_ac_4=input("Por favor deme su nombre de espia: ")

while energia>0 or tiempo>0 or cerraduras_abiertas<3:
    print("Que vas a hacer:\n1-Forzar cerradura\n2-Hackear panel\n3-Descansar")
    print(f"Energia: {energia}\nTiempo restante: {tiempo} \nAlarma activa: {alarma}\nCerraduras abiertas: {cerraduras_abiertas}")
    acc_Espia_act_4=input("Ingrese el nunmero de la accion a seguir: ")
    while not acc_Espia_act_4.isdigit() or int(acc_Espia_act_4)<1 or int(acc_Espia_act_4)>3:
        acc_Espia_act_4=input("ERROR:\nIngrese el nunmero de la accion a seguir(Del 1 al 3): ")
    if acc_Espia_act_4=="1":#forzar cerradura
        if alarma==False:#Mientras la alarma no este activa
            print("Has abierto una cerradura")
            energia-=20
            tiempo-=2
            cerraduras_abiertas+=1
            forzar_seguidas+=1
        elif energia<40:#si la eneria es menor a 40 hay peligro de alarma
            adv_alarma=input("Cuidado hay riesgo de alarma, deme un numero del 1 al 3: ")
            while not adv_alarma.isdigit() or int(adv_alarma)<1 or int(adv_alarma)>3:
                adv_alarma=input("ERROR\nCuidado hay riesgo de alarma, deme un numero del 1 al 3: ")
            if adv_alarma=="3":#si elige tres salta la alarma
                print("Ha saltado la alarma")
                alarma==True
                forzar_seguidas+=1
        elif forzar_seguidas>=3:#Si lo hace 3 veces segudas se traba la cerrdura y pierde energia
            print("La cerradura se ha trabado")
            energia-=20
            tiempo-=2
    elif acc_Espia_act_4=="2":#Hackear panel
            for i in range(1,5):#tiene 4 intentos para encontrar el codigo parcial
                print(f"Fase {i}/4")
                palabra_clave=input("Por favor ingrese una palabra: ")
                while not palabra_clave.isalpha():
                    palabra_clave=input("ERROR\nPor favor ingrese una palabra(Solo letras): ")
                codigo_parcial+=palabra_clave
                if len(codigo_parcial)>=8:#si es mayor o igual a 8 se abre una cerradura y termina
                    print("Abrio una cerradura")
                    cerraduras_abiertas+=1
                    break
                else:#si no tiene otro intento
                    print("Intente nuevamente")
            if len(codigo_parcial)<8:#si el codigo es menor a 8 no lo logra
                print("No has logrado hackear el panel")
            codigo_parcial=""
    elif acc_Espia_act_4=="3":#Descansar
        if alarma==False and energia<100:
            print("Has descansado bien por un rato(+15 de enregia)")
            energia+=15
            tiempo-=1
        elif alarma==True:#si la alarma esta activa no va a poder descansar bien
            print("No has podido descansar mucho por la alarma (+5 de energia)")
            energia+=5
            tiempo-=1
        elif energia>=100:
            print("Tu energia ya esta al maximo")
            tiempo-=1

#Actividad 5
vid_gladiadior=100
vida_enemigo=100
pociones=3
turno_gladiador=True
dano_AP=15#Daño ataque pesado
dano_enemigo=12
juego_terminado=False

gladiador_nombre=input("Por favor ingrese el nombre del gladiador: ")
while not gladiador_nombre.isalpha():gladiador_nombre=input("Por favor ingrese el nombre del gladiador(solo letras): ") #validacion
print(f"¡El combate de {gladiador_nombre} contra Enemigo inicia!")
while juego_terminado==False:
    print(f"Que hara {gladiador_nombre}:\nVida de {gladiador_nombre}: {vid_gladiadior} \nVida del Enemigo: {vida_enemigo} \n1-Ataque pesado\n2-Rafaga veloz\n3-curar")
    opcion_Gladiador_act_5=input("Ingrese el numero de la accion a tomar: ")
    while not opcion_Gladiador_act_5.isdigit() or int(opcion_Gladiador_act_5)<1 or int(opcion_Gladiador_act_5)>3:
        opcion_Gladiador_act_5=input("ERROR\nIngrese el numero de la accion a tomar(Del 1 al 3): ")
    if opcion_Gladiador_act_5=="1":#Ataque pesado
        if vida_enemigo<20:#Si la vida del enemigo es menor a 20 da un golpe critico
            dano_AP=dano_AP*(1.5)
            vida_enemigo-=dano_AP
        else :#si la vida del enemigo no es menor a 20  golpea normal
            vida_enemigo-=dano_AP
        print(f"¡Atacaste al enemigo por {dano_AP} de daño")
        turno_gladiador=False
    elif opcion_Gladiador_act_5 =="2":#Rafaga veloz
        for i in range(1,4):
            print("Golpe conectado por 5 de daño")
            vida_enemigo-=5
        turno_gladiador=False
    elif opcion_Gladiador_act_5=="3":#Curar
        if vid_gladiadior>=100:#si esta a vida completa no se curara mas
            print("Tu vida esta al maximo!")                    
        elif pociones<=0:#si no le queda pociones
            print("No te quedan mas pociones!")
        elif vid_gladiadior<100:
            print("Te has curado 30 puntos de vida!")
            vid_gladiadior+=30
            pociones-=1
        turno_gladiador=False
    if turno_gladiador==False:#Turno enemigo
        print(f"el enemigo ataco por {dano_enemigo} puntos de daño!")
        vid_gladiadior-=dano_enemigo#Resta 12 de vida
        turno_gladiador=True
    if vid_gladiadior<=0 or vida_enemigo<=0:
        juego_terminado=True
if vid_gladiadior<=0:
    print(f"Derrota, {gladiador_nombre} ha caido en batalla!")
elif vida_enemigo<=0:
    print(f"Victoria, {gladiador_nombre} ha ganado el combate!")