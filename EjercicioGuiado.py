1
# Función consultar registros
def consultar_registros(conexion):
    try:
        print("\n\t\tCONSULTA ESTUDIANTE:\n")  
        SQL_QUERY = """
        SELECT IDEstudiante,NombreEstudiante,ApellidoEstudiante,Email,Telefono
        FROM Estudiantes
        """
        cursor = conexion.cursor()
        cursor.execute(SQL_QUERY)
        records = cursor.fetchall()
        for r in records:
            print(f"{r.IDEstudiante}\t{r.NombreEstudiante}\t{r.ApellidoEstudiante}\t{r.Email}\t{r.Telefono}")
    
    except Exception as e:
        print("\n \t Ocurrió un error al consultar a SQL Server: \n\n", e)
    finally:
        print("\n\n Proceso Consulta Finalizada")


# Función insertar registros
def insertar_registro(conexion):
    try:
        micursor = conexion.cursor()
        SENTENCIA_SQL = """
        INSERT INTO Estudiantes
        (IDEstudiante,NombreEstudiante,ApellidoEstudiante,Email,Telefono)
        VALUES(?,?,?,?,?)
        """
        print("\n\t\tINSERTAR NUEVO ESTUDIANTE:\n")  
        l_IDEstudiante = int(input("Ingrese ID del Estudiante: \t"))
        l_NombreEstudiante = input("Ingrese Nombre Estudiante: \t")
        l_ApellidoEstudiante = input("Ingrese Apellido Estudiante:\t")
        l_Email = input("Ingrese Email Estudiante: \t")
        l_Telefono = input("Ingrese Telefono Estudiante:\t")   
         
        micursor.execute(SENTENCIA_SQL, (l_IDEstudiante, l_NombreEstudiante, l_ApellidoEstudiante, l_Email, l_Telefono))
        conexion.commit()
        print("\nOk ... Inserción Exitosa: \n")        
    except Exception as e:
        print("\nError al insertar:", e)


# Función eliminar registros
def eliminar_registro(conexion):
    try:
        micursor = conexion.cursor()
        SENTENCIA_SQL = """DELETE FROM Estudiantes WHERE IDEstudiante=?"""
        print("\n\tEliminar Registro Estudiante:\n")
        l_IDEstudiante = int(input("Ingrese ID del Estudiante a eliminar: \t"))
        micursor.execute(SENTENCIA_SQL, (l_IDEstudiante,))
        conexion.commit()   
        print("Ok ... Eliminación Exitosa: \n")
    except Exception as e:
        print("\nError al eliminar:", e)


# Función actualizar registros
def actualizar_registro(conexion):
    try:
        micursor = conexion.cursor()
        SENTENCIA_SQL = """UPDATE Estudiantes SET Email = ? WHERE IDEstudiante= ?"""
        print("\n\tActualizar Información Estudiante:\n")
        l_IDEstudiante = int(input("Ingrese ID del Estudiante: \t"))
        l_Email = input("Ingrese Nuevo E-Mail Estudiante: \t")
        micursor.execute(SENTENCIA_SQL, (l_Email, l_IDEstudiante))
        conexion.commit()
        print("\nOk ... Actualización Exitosa: \n")   
    except Exception as e:
        print("\nError al actualizar:", e)


# Función mostrar opciones
def mostrar_opciones_crud():
    print("\t****************************")  
    print("\t** SISTEMA CRUD UDEMYTEST **")  
    print("\t****************************")  
    print("\tOpciones CRUD:\n")
    print("\t1. Crear registro")
    print("\t2. Consultar registros")
    print("\t3. Actualizar registro")
    print("\t4. Eliminar registro")
    print("\t5. Salir\n\n")


# -----------------------------
#  Programa principal
# -----------------------------
import pyodbc

name_server = 'UPEAULA-31213'
database = 'UDEMYTEST1'
username = 'pythonconect'
password = 'UDLA'
controlador_odbc = 'ODBC Driver 17 for SQL Server'

connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};UID={username};PWD={password}'

try:
    conexion = pyodbc.connect(connection_string) 
except Exception as e:
    print("\n \t Ocurrió un error al conectar a SQL Server: \n\n", e)    
else:  
    while True:
        mostrar_opciones_crud()
        opcion = input("Seleccione una opción 1-5:\t")
        
        if opcion == '1':
            insertar_registro(conexion)
        elif opcion == '2':
            consultar_registros(conexion)
        elif opcion == '3':
            actualizar_registro(conexion)
        elif opcion == '4':
            eliminar_registro(conexion)
        elif opcion == '5':
            print("Saliendo del programa..\n\n.")
            break
        else:
            print("Opción no válida.\n")   
finally:
    conexion.close()
    print("Conexión Cerrada: \n")
