import customtkinter as ctk
import mysql.connector
from tkinter import messagebox
import CTkTable as t
from datetime import datetime

# Variable global para almacenar registros
registros_globales = []

def conectar_bd():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="", 
            database="sindicato"
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Error de Base de Datos", f"No se pudo conectar: {err}")
        return None


def insertar_conductor(nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo, 
                       nacionalidad, tipo_sangre, ci, estado_civil, telefono, direccion, fecha_ingreso):
    conexion = conectar_bd()
    if conexion:
        cursor = conexion.cursor()
        consulta_sql = """
            INSERT INTO conductor (nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo,
                                   nacionalidad, tipo_sangre, ci, estado_civil, telefono, direccion, fecha_ingreso)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        try:
            cursor.execute(consulta_sql, (nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo,
                                          nacionalidad, tipo_sangre, ci, estado_civil, telefono, direccion, fecha_ingreso))
            conexion.commit()
            listar_conductores()
            limpiar_campos()
            messagebox.showinfo("Éxito", "Conductor registrado con éxito")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"No se pudo insertar: {err}")
        finally:
            cursor.close()
            conexion.close()

def modificar_conductor():
    if not id_seleccionado.get():
        messagebox.showwarning("Advertencia", "Selecciona un conductor para modificar")
        return
    
    nombre = detalle_nombre.get()
    apellido_paterno = detalle_apellido_paterno.get()
    apellido_materno = detalle_apellido_materno.get()
    fecha_nacimiento = detalle_fecha_nacimiento.get()
    sexo = detalle_sexo.get()
    nacionalidad = detalle_nacionalidad.get()
    tipo_sangre = detalle_tipo_sangre.get()
    ci = detalle_ci.get()
    estado_civil = detalle_estado_civil.get()
    telefono = detalle_telefono.get()
    direccion = detalle_direccion.get()
    fecha_ingreso = detalle_fecha_ingreso.get()
    
    if (nombre and apellido_paterno and apellido_materno and fecha_nacimiento and sexo and 
        ci and estado_civil and telefono and direccion and fecha_ingreso):
        
        conexion = conectar_bd()
        if conexion:
            cursor = conexion.cursor()
            consulta_sql = """
                UPDATE conductor 
                SET nombre=%s, apellido_paterno=%s, apellido_materno=%s, fecha_nacimiento=%s, sexo=%s,
                    nacionalidad=%s, tipo_sangre=%s, ci=%s, estado_civil=%s, telefono=%s, direccion=%s, fecha_ingreso=%s
                WHERE id=%s
            """
            try:
                cursor.execute(consulta_sql, (nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo,
                                              nacionalidad, tipo_sangre, ci, estado_civil, telefono, direccion, 
                                              fecha_ingreso, id_seleccionado.get()))
                conexion.commit()
                listar_conductores()
                limpiar_campos()
                messagebox.showinfo("Éxito", "Conductor modificado con éxito")
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"No se pudo modificar: {err}")
            finally:
                cursor.close()
                conexion.close()
    else:
        messagebox.showwarning("Advertencia", "Completa todos los campos obligatorios")

def eliminar_conductor():
    if not id_seleccionado.get():
        messagebox.showwarning("Advertencia", "Selecciona un conductor para eliminar")
        return
    
    respuesta = messagebox.askyesno("Confirmar", "¿Estás seguro de eliminar este conductor?")
    if respuesta:
        conexion = conectar_bd()
        if conexion:
            cursor = conexion.cursor()
            consulta_sql = "DELETE FROM conductor WHERE id=%s"
            try:
                cursor.execute(consulta_sql, (id_seleccionado.get(),))
                conexion.commit()
                listar_conductores()
                limpiar_campos()
                messagebox.showinfo("Éxito", "Conductor eliminado con éxito")
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"No se pudo eliminar: {err}")
            finally:
                cursor.close()
                conexion.close()

def limpiar_campos():
    detalle_nombre.delete(0, "end")
    detalle_apellido_paterno.delete(0, "end")
    detalle_apellido_materno.delete(0, "end")
    detalle_fecha_nacimiento.delete(0, "end")
    detalle_sexo.set("")
    detalle_nacionalidad.delete(0, "end")
    detalle_tipo_sangre.set("")
    detalle_ci.delete(0, "end")
    detalle_estado_civil.set("")
    detalle_telefono.delete(0, "end")
    detalle_direccion.delete(0, "end")
    detalle_fecha_ingreso.delete(0, "end")
    id_seleccionado.set("")

def cargar_datos_conductor(event):
    # Obtener el widget de la tabla
    tabla_widget = event.widget
    try:
        # Obtener la fila seleccionada
        fila = tabla_widget.get()
        if fila and len(fila) > 1:  # Si hay datos y no es solo la cabecera
            # La primera fila es la cabecera, las demás son datos
            # Necesitamos identificar qué fila se seleccionó
            pass
    except:
        pass

def listar_conductores():
    global registros_globales
    conexion = conectar_bd()
    if conexion.is_connected():
        cursor = conexion.cursor()
        consulta_sql = """
            SELECT id, nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo, 
                   nacionalidad, tipo_sangre, ci, estado_civil, telefono, direccion, fecha_ingreso 
            FROM conductor
        """
        cursor.execute(consulta_sql)
        registros = cursor.fetchall()
        registros_globales = registros  # Guardar para selección
        cabecera = ["ID", "Nombre", "Ap. Paterno", "Ap. Materno", "F. Nacimiento", "Sexo", 
                    "Nacionalidad", "Tipo Sangre", "CI", "Estado Civil", "Teléfono", "Dirección", "F. Ingreso"]
        total = [cabecera] + list(registros)

        for widget in listado_frame.winfo_children():
            widget.destroy()

        tabla = t.CTkTable(listado_frame, values=total, header_color="red", command=seleccionar_fila)
        tabla.pack(expand=True, fill="both", padx=5, pady=5, side="bottom")

        cursor.close()
        conexion.close()

def seleccionar_fila(args):
    fila = args["row"]
    # Si se selecciona la cabecera, no hacer nada
    if fila == 0:
        return
    
    # Obtener los datos de la fila seleccionada (fila - 1 porque la primera es cabecera)
    if fila <= len(registros_globales):
        datos = registros_globales[fila - 1]
        
        # Cargar datos en los campos
        id_seleccionado.set(datos[0])
        
        # Limpiar campos primero
        detalle_nombre.delete(0, "end")
        detalle_apellido_paterno.delete(0, "end")
        detalle_apellido_materno.delete(0, "end")
        detalle_fecha_nacimiento.delete(0, "end")
        detalle_nacionalidad.delete(0, "end")
        detalle_ci.delete(0, "end")
        detalle_telefono.delete(0, "end")
        detalle_direccion.delete(0, "end")
        detalle_fecha_ingreso.delete(0, "end")
        
        # Insertar nuevos valores
        detalle_nombre.insert(0, datos[1] or "")
        detalle_apellido_paterno.insert(0, datos[2] or "")
        detalle_apellido_materno.insert(0, datos[3] or "")
        detalle_fecha_nacimiento.insert(0, str(datos[4]) if datos[4] else "")
        detalle_sexo.set(datos[5] or "")
        detalle_nacionalidad.insert(0, datos[6] or "")
        detalle_tipo_sangre.set(datos[7] or "")
        detalle_ci.insert(0, datos[8] or "")
        detalle_estado_civil.set(datos[9] or "")
        detalle_telefono.insert(0, datos[10] or "")
        detalle_direccion.insert(0, datos[11] or "")
        detalle_fecha_ingreso.insert(0, str(datos[12]) if datos[12] else "")
        
        messagebox.showinfo("Info", f"Conductor ID {datos[0]} seleccionado")

def guardar():
    nombre = detalle_nombre.get()
    apellido_paterno = detalle_apellido_paterno.get()
    apellido_materno = detalle_apellido_materno.get()
    fecha_nacimiento = detalle_fecha_nacimiento.get()
    sexo = detalle_sexo.get()
    nacionalidad = detalle_nacionalidad.get()
    tipo_sangre = detalle_tipo_sangre.get()
    ci = detalle_ci.get()
    estado_civil = detalle_estado_civil.get()
    telefono = detalle_telefono.get()
    direccion = detalle_direccion.get()
    fecha_ingreso = detalle_fecha_ingreso.get()

    if (nombre and apellido_paterno and apellido_materno and fecha_nacimiento and sexo and 
        ci and estado_civil and telefono and direccion and fecha_ingreso):
        insertar_conductor(nombre, apellido_paterno, apellido_materno, fecha_nacimiento, sexo,
                          nacionalidad, tipo_sangre, ci, estado_civil, telefono, direccion, fecha_ingreso)
    else:
        messagebox.showwarning("Advertencia", "Completa todos los campos obligatorios antes de guardar.")

Ventana_Chofer = ctk.CTk(fg_color="black")
Ventana_Chofer.title("Registro de Conductores")
Ventana_Chofer.geometry("800x800")

# Variable para almacenar el ID del conductor seleccionado
id_seleccionado = ctk.StringVar()

# Título
frame_titulo = ctk.CTkFrame(Ventana_Chofer, fg_color="#1e88e5", corner_radius=10, height=50)
frame_titulo.pack(padx=5, pady=5, fill="x")
titulo = ctk.CTkLabel(frame_titulo, text="REGISTRO DE CONDUCTORES", text_color="white", font=("Arial", 16, "bold"))
titulo.pack(pady=10)

frame_contenedor = ctk.CTkFrame(Ventana_Chofer)
frame_contenedor.pack(padx=10, pady=5, fill="both", expand=True)

# Frame con scroll para los campos
frame_detalle = ctk.CTkScrollableFrame(frame_contenedor, fg_color="#1e88e5", corner_radius=10)
frame_detalle.pack(padx=5, pady=5, side="left", fill="both", expand=True)

campos = [
    ("NOMBRE *", "detalle_nombre", "entry"),
    ("APELLIDO PATERNO *", "detalle_apellido_paterno", "entry"),
    ("APELLIDO MATERNO *", "detalle_apellido_materno", "entry"),
    ("FECHA NACIMIENTO (AAAA-MM-DD) *", "detalle_fecha_nacimiento", "entry"),
    ("SEXO *", "detalle_sexo", "combo", ["Masculino", "Femenino"]),
    ("NACIONALIDAD", "detalle_nacionalidad", "entry"),
    ("TIPO DE SANGRE", "detalle_tipo_sangre", "combo", ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]),
    ("C.I. *", "detalle_ci", "entry"),
    ("ESTADO CIVIL *", "detalle_estado_civil", "combo", ["Soltero", "Casado", "Divorciado", "Viudo"]),
    ("TELÉFONO *", "detalle_telefono", "entry"),
    ("DIRECCIÓN *", "detalle_direccion", "entry"),
    ("FECHA INGRESO (AAAA-MM-DD) *", "detalle_fecha_ingreso", "entry")
]

entradas = {}
for campo_info in campos:
    texto = campo_info[0]
    var = campo_info[1]
    tipo = campo_info[2]
    
    label = ctk.CTkLabel(frame_detalle, text=texto, text_color="white", font=("Arial", 11))
    label.pack(pady=(8, 2))
    
    if tipo == "entry":
        entrada = ctk.CTkEntry(frame_detalle, width=300)
        entrada.pack(pady=(0, 5))
    elif tipo == "combo":
        opciones = campo_info[3]
        entrada = ctk.CTkComboBox(frame_detalle, values=opciones, width=300)
        entrada.pack(pady=(0, 5))
    
    entradas[var] = entrada

detalle_nombre = entradas["detalle_nombre"]
detalle_apellido_paterno = entradas["detalle_apellido_paterno"]
detalle_apellido_materno = entradas["detalle_apellido_materno"]
detalle_fecha_nacimiento = entradas["detalle_fecha_nacimiento"]
detalle_sexo = entradas["detalle_sexo"]
detalle_nacionalidad = entradas["detalle_nacionalidad"]
detalle_tipo_sangre = entradas["detalle_tipo_sangre"]
detalle_ci = entradas["detalle_ci"]
detalle_estado_civil = entradas["detalle_estado_civil"]
detalle_telefono = entradas["detalle_telefono"]
detalle_direccion = entradas["detalle_direccion"]
detalle_fecha_ingreso = entradas["detalle_fecha_ingreso"]

# Nota de campos obligatorios
nota = ctk.CTkLabel(frame_detalle, text="* Campos obligatorios", text_color="yellow", font=("Arial", 9, "italic"))
nota.pack(pady=5)

# Botones
frame_botones = ctk.CTkFrame(frame_contenedor, fg_color="#1e88e5", corner_radius=10, width=150)
frame_botones.pack(padx=5, pady=5, side="left", fill="y")

boton_insertar = ctk.CTkButton(frame_botones, text="INSERTAR", fg_color="black", text_color="white", command=guardar, width=130)
boton_insertar.pack(pady=5, padx=10)

boton_modificar = ctk.CTkButton(frame_botones, text="MODIFICAR", fg_color="black", text_color="white", command=modificar_conductor, width=130)
boton_modificar.pack(pady=5, padx=10)

boton_eliminar = ctk.CTkButton(frame_botones, text="ELIMINAR", fg_color="black", text_color="white", command=eliminar_conductor, width=130)
boton_eliminar.pack(pady=5, padx=10)

boton_cancelar = ctk.CTkButton(frame_botones, text="CANCELAR", fg_color="black", text_color="white", command=limpiar_campos, width=130)
boton_cancelar.pack(pady=5, padx=10)

boton_listar = ctk.CTkButton(frame_botones, text="LISTAR", fg_color="black", text_color="white", command=listar_conductores, width=130)
boton_listar.pack(pady=5, padx=10)

# Tabla
listado_frame = ctk.CTkFrame(Ventana_Chofer, fg_color="#1e88e5")
listado_frame.pack(pady=10, padx=10, fill="both", expand=True)
tabla = t.CTkTable(listado_frame, header_color="red")
tabla.pack(expand=True, fill="both", padx=5, pady=5)

Ventana_Chofer.mainloop()
