from menu import mostrar_menu

def agregar_plan(self, nombre_plan, tipo, duracion_meses, acceso_piscina, incluye_clases, horario):
    self.nombre_plan = nombre_plan

    self.tipo = tipo


    self.duracion_meses = duracion_meses
    self.acceso_piscina = acceso_piscina
    self.incluye_clases = incluye_clases
    self.horario = horario
    
    nombre_plan.getNombreplan(self)
    return self.nombre_plan
    
    getTipo(tipo)
    return self.tipo
    getDuracion_meses(self, duracion_meses)
    return self.duracion_meses

    getAcceso_piscina(self, acceso_piscina)
    return self.acceso_piscina

    getIncluye_clases(self, incluye_clases)
    return self.incluye_clases

    getHorario(self, horario)
    return self.horario
def cupos_tipo(self, tipo):
    self.tipo = tipo

def buscar_codigo(self, codigo):
    self.codigo = codigo
    len(diccionario_planes)
    if buscar_codigo in len(diccionario_planes):
        buscar_codigo = True
        return
    else:
        buscar_codigo = False
        return

def actualizar_precio(self, codigo, nuevo_precio):
    self.codigo = codigo
    self.nuevo_precio = nuevo_precio
    if buscar_codigo == True:
        actualizar_precio == True
    else:
        actualizar_precio == False

planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True,
'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}


diccionario_planes = []
continuar = False
while not continuar:
    mostrar_menu()
    try:
        opcion = int(input("Ingrese la opcion que desea utilizar: "))
    except ValueError:
        print("Error, opcion no valida")
    else:
        if opcion > 6 or opcion < 1:
            print("Error, opcion ingresada no correspondiente a las opciones disponibles")
        elif opcion == 1:
            try:
                print(planes)
                cupo_plan = input("ingrese el tipo de plan: ").strip().lower()
                if not cupo_plan == "mensual" or cupo_plan == "trimestral" or cupo_plan == "anual":
                    print("Error, los datos ingresados no son correctos")
            except:
                print("Error, ingrese opciones validar: (mensual, trimestral o anual)")
            else:
                cupo_plan.pop(diccionario_planes[0])


        elif opcion == 2:
            try:
                print(planes)
                precio_min = int(input("Ingrese un precio minimo que desea filtrar: "))
                precio_max = int(input("Ingrese un precio maximo que desea filtrar "))
            except ValueError:
                print("Error, datos ingresados no son validos")
            else:
                len(diccionario_planes)

                
        elif opcion == 3:
            try:
                print(planes)
                codigo_plan = input("Ingrese el codigo de plan: ")
                precio_a_asignar = int(input("Ingrese el preico que se desea asignar: "))
            except ValueError:
                print("Error, Datos ingresados no son correctos.")
            else:
                buscar_codigo()


        elif opcion == 4:
            try:
                print(planes)
                codigo = input("Codigo: ").strip()
                nombre = input("Nombre: ").strip()
                tipo = input("Tipo: ")
                duracion = int(input("Duracion: "))
                acceso_piscina = input("Acceso piscina (si/no) (s/n): ")
                incluye_clases = input("Incluye clases (si/no) (s/n): ")
                horario = input("Horario: ").strip()
                precio = int(input("Precio: "))
                cupos = int(input("Cupos: "))
            except ValueError:
                print("Error, datos ingresados no son validos. ")
            else:
                agregar_plan()


        elif opcion == 5:
            print(planes)


        elif opcion == 6:
            print("Programa Finalizado")
            continuar = True


        else:
            print("Error, opcion no valida, intente nuevamente")
            continuar = False



                

            

