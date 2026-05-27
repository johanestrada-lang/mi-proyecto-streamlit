import streamlit as st
import pandas as pd
import numpy as np

# Importación de tus librerías externas (sin tildes)
import libreria_funciones_proyecto1 as funcs
import libreria_clases_proyecto1 as clases

# Configuración de la página
st.set_page_config(
    page_title="Control de Gestión Corporativa",
    page_icon="📊",
    layout="wide"
)

# =========================================================================
# PERSISTENCIA DE DATOS (st.session_state)
# =========================================================================
if 'ej1_ingresos' not in st.session_state:
    st.session_state.ej1_ingresos = []
if 'ej1_gastos' not in st.session_state:
    st.session_state.ej1_gastos = []

if 'ej2_data' not in st.session_state:
    st.session_state.ej2_data = {'Nombres': [], 'Salarios': [], 'Desempenio': []}

if 'ej3_historico' not in st.session_state:
    st.session_state.ej3_historico = []

if 'ej4_empleados' not in st.session_state:
    # Datos iniciales simulados para el CRUD de Empleados
    st.session_state.ej4_empleados = [
        {"id": 1, "nombre": "Carlos Mendoza", "salario": 4500.0, "bono": 10, "descuento": 5},
        {"id": 2, "nombre": "Ana Peralta", "salario": 5200.0, "bono": 15, "descuento": 4}
    ]
if 'ej4_counter' not in st.session_state:
    st.session_state.ej4_counter = 3


# =========================================================================
# MENÚ LATERAL DE NAVEGACIÓN (Requerimiento de la Guía)
# =========================================================================
st.sidebar.title("Menú Principal")
opcion = st.sidebar.selectbox(
    "Selecciona una sección:",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)


# =========================================================================
# SECCIÓN: HOME
# =========================================================================
if opcion == "Home":
    st.title("📊 Sistema de Analítica y Gestión Operativa")
    st.subheader("Módulo 1: Python Fundamentals - Proyecto Aplicado")
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        ### **Descripción del Proyecto**
        Esta plataforma interactiva consolida los conceptos fundamentales revisados en el módulo, implementando un entorno web nativo con **Streamlit**. 
        El sistema está diseñado para resolver flujos analíticos comunes en la gestión de negocios:
        
        * **Ejercicio 1:** Estructuras de control y manipulación de colecciones (Listas).
        * **Ejercicio 2:** Análisis numérico y vectorización utilizando matrices en **NumPy**.
        * **Ejercicio 3:** Modularización y consumo de algoritmos financieros mediante **Funciones Externas**.
        * **Ejercicio 4:** Modelado de entidades del mundo real mediante **Programación Orientada a Objetos (POO)** y operaciones **CRUD**.
        """)
    with col2:
        st.info("""
        **Ficha de Entrega:**
        * **Curso:** Python for Analytics
        * **Entregable:** Proyecto Aplicado 1
        * **Plataforma de Despliegue:** Streamlit Cloud
        """)


# =========================================================================
# SECCIÓN: EJERCICIO 1 (Estructuras de Control y Listas)
# =========================================================================
elif opcion == "Ejercicio 1":
    st.title("💰 Ejercicio 1: Balance de Flujo de Caja")
    st.markdown("Clasificación de flujos financieros utilizando listas de Python y estructuras lógicas `if/else`.")
    st.markdown("---")
    
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Registrar Ingreso")
        ingreso = st.number_input("Monto de Ingreso (S/.):", min_value=0.0, step=100.0, key="add_ing")
        if st.button("Añadir Ingreso"):
            if ingreso > 0:
                st.session_state.ej1_ingresos.append(ingreso)
                st.success(f"Ingreso de S/. {ingreso:,.2f} registrado.")
    with c2:
        st.subheader("Registrar Gasto")
        gasto = st.number_input("Monto de Gasto (S/.):", min_value=0.0, step=100.0, key="add_gas")
        if st.button("Añadir Gasto"):
            if gasto > 0:
                st.session_state.ej1_gastos.append(gasto)
                st.error(f"Gasto de S/. {gasto:,.2f} registrado.")
                
    st.markdown("---")
    st.subheader("Resumen de Saldos")
    tot_ing = sum(st.session_state.ej1_ingresos)
    tot_gas = sum(st.session_state.ej1_gastos)
    balance = tot_ing - tot_gas
    
    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.metric("Total Ingresos", f"S/. {tot_ing:,.2f}")
    col_m2.metric("Total Gastos", f"S/. {tot_gas:,.2f}")
    col_m3.metric("Balance Neto", f"S/. {balance:,.2f}", delta=balance)
    
    # Estructura de control para evaluar el estatus financiero
    if balance > 0:
        st.success("📈 **Estado Financiero Saludable:** Los ingresos mitigan los costos operativos.")
    elif balance < 0:
        st.error("📉 **Alerta de Déficit:** El volumen de gastos supera la liquidez disponible.")
    else:
        st.warning("⚖️ **Punto de Equilibrio:** No hay margen de ganancia acumulado en el periodo.")


# =========================================================================
# SECCIÓN: EJERCICIO 2 (NumPy, Arreglos y DataFrame)
# =========================================================================
elif opcion == "Ejercicio 2":
    st.title("📦 Ejercicio 2: Distribución de Salarios con NumPy")
    st.markdown("Análisis estadístico rápido utilizando arrays vectorizados de NumPy a partir de entradas dinámicas.")
    st.markdown("---")
    
    with st.form("input_numpy"):
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            name = st.text_input("Nombre del Colaborador:")
        with col_f2:
            salary = st.number_input("Salario Base Mensual (S/.):", min_value=500.0, step=100.0)
        
        submitted = st.form_submit_button("Registrar en Matriz")
        if submitted and name.strip() != "":
            st.session_state.ej2_data['Nombres'].append(name)
            st.session_state.ej2_data['Salarios'].append(salary)
            st.success(f"Registrado: {name}")

    if st.session_state.ej2_data['Nombres']:
        # Conversión requerida a vectores NumPy
        arr_salarios = np.array(st.session_state.ej2_data['Salarios'])
        arr_nombres = np.array(st.session_state.ej2_data['Nombres'])
        
        df_personal = pd.DataFrame({
            "Colaborador": arr_nombres,
            "Salario Base": arr_salarios
        })
        
        st.subheader("Base de Datos Activa")
        st.dataframe(df_personal, use_container_width=True)
        
        # Cálculos numéricos avanzados con NumPy
        st.subheader("📊 Análisis Estadístico Metrificado (NumPy)")
        cx1, cx2, cx3 = st.columns(3)
        cx1.metric("Masa Salarial Total", f"S/. {np.sum(arr_salarios):,.2f}")
        cx2.metric("Salario Promedio", f"S/. {np.mean(arr_salarios):,.2f}")
        cx3.metric("Desviación Estándar", f"S/. {np.std(arr_salarios):,.2f}")
    else:
        st.info("Ingresa personal para inicializar los vectores de análisis.")


# =========================================================================
# SECCIÓN: EJERCICIO 3 (Uso de Funciones de Librería Externa)
# =========================================================================
elif opcion == "Ejercicio 3":
    st.title("🧮 Ejercicio 3: Cálculo Financiero Automatizado")
    st.markdown("Mapeo y procesamiento consumiendo la función `calcular_depreciacion_lineal` de tu librería de funciones.")
    st.markdown("---")
    
    st.subheader("Simulador de Depreciación de Activos Fijos")
    col_v1, col_v2, col_v3 = st.columns(3)
    with col_v1:
        costo_activo = st.number_input("Costo Inicial del Activo (S/.):", min_value=100.0, value=50000.0, step=1000.0)
    with col_v2:
        valor_residual = st.number_input("Valor Residual / Salvamento (S/.):", min_value=0.0, value=5000.0, step=500.0)
    with col_v3:
        vida_util = st.number_input("Vida Útil Estimada (Años):", min_value=1, value=5, step=1)
        
    if st.button("Ejecutar Cálculo Modular", type="primary"):
        try:
            # Llamada directa a tu archivo externo libreria_funciones_proyecto1.py
            res_dep = funcs.calcular_depreciacion_lineal(costo_activo, valor_residual, int(vida_util))
            
            st.success("Cálculo ejecutado exitosamente desde la librería externa.")
            st.metric("Depreciación Anual Fija", f"S/. {res_dep['depreciacion_anual']:,.2f}")
            
            # Crear la tabla de amortización/depreciación solicitada implícitamente
            st.subheader("Tabla de Desvalorización del Activo")
            tabla_datos = []
            for item in res_dep['tabla_depreciacion']:
                tabla_datos.append({
                    "Año": item['año'],
                    "Cargo Depreciación": item['depreciacion'],
                    "Depreciación Acumulada": item['depreciacion_acumulada'],
                    "Valor Neto en Libros": item['valor_libro']
                })
            st.dataframe(pd.DataFrame(tabla_datos), use_container_width=True)
            
        except Exception as e:
            st.error(f"Error en la lógica del cálculo: {e}")


# =========================================================================
# SECCIÓN: EJERCICIO 4 (POO & CRUD Completo con Clases)
# =========================================================================
elif opcion == "Ejercicio 4":
    st.title("💼 Ejercicio 4: Gestión de Planillas y Nómina (POO)")
    st.markdown("Sistema CRUD interactivo que instancia objetos de la clase `Empleado` declarada en tu librería de clases.")
    st.markdown("---")
    
    tab_read, tab_create, tab_update, tab_delete = st.tabs([
        "🔍 Visualizar Nómina Actual", "➕ Contratar Empleado", "✏️ Modificar Condiciones", "❌ Retirar de Planilla"
    ])
    
    # ----- READ -----
    with tab_read:
        st.subheader("Reporte de Salarios Consolidados vía Métodos de Clase")
        if st.session_state.ej4_empleados:
            registros_poo = []
            for emp in st.session_state.ej4_empleados:
                # Instanciamos el objeto usando tu clase real
                obj_emp = clases.Empleado(
                    nombre=emp['nombre'],
                    salario_base=emp['salario'],
                    porcentaje_bono=emp['bono'],
                    porcentaje_descuento=emp['descuento']
                )
                registros_poo.append({
                    "ID": emp['id'],
                    "Nombre": obj_emp.nombre,
                    "Salario Base": obj_emp.salario_base,
                    "Bono Calculado": obj_emp.calcular_bono(),
                    "Descuento Aplicado": obj_emp.calcular_descuento(),
                    "Sueldo Neto Recibir": obj_emp.calcular_salario_neto()
                })
            st.dataframe(pd.DataFrame(registros_poo), use_container_width=True)
        else:
            st.info("No hay personal en planilla.")
            
    # ----- CREATE -----
    with tab_create:
        st.subheader("Ingresar Nuevo Perfil Profesional")
        n_name = st.text_input("Nombre Completo:")
        n_sal = st.number_input("Sueldo Fijo Mensual (S/.):", min_value=1025.0, value=2500.0)
        n_bono = st.slider("Porcentaje de Bono por Desempeño (%):", 0, 100, 10)
        n_desc = st.slider("Porcentaje de Retención / Descuento (%):", 0, 100, 5)
        
        if st.button("Registrar e Instanciar"):
            if n_name.strip() != "":
                st.session_state.ej4_empleados.append({
                    "id": st.session_state.ej4_counter, "nombre": n_name, "salario": n_sal, "bono": n_bono, "descuento": n_desc
                })
                st.session_state.ej4_counter += 1
                st.success(f"Empleado '{n_name}' añadido correctamente.")
                st.rerun()
                
    # ----- UPDATE -----
    with tab_update:
        st.subheader("Actualizar Parámetros Laborales")
        if st.session_state.ej4_empleados:
            opciones = {e['nombre']: e for e in st.session_state.ej4_empleados}
            seleccionado = st.selectbox("Selecciona empleado para modificar:", list(opciones.keys()))
            emp_target = opciones[seleccionado]
            
            u_sal = st.number_input("Nuevo Salario Fijo:", value=emp_target['salario'])
            u_bono = st.slider("Nuevo % de Bono:", 0, 100, emp_target['bono'])
            u_desc = st.slider("Nuevo % de Descuento:", 0, 100, emp_target['descuento'])
            
            if st.button("Guardar Cambios"):
                for e in st.session_state.ej4_empleados:
                    if e['id'] == emp_target['id']:
                        e['salario'] = u_sal
                        e['bono'] = u_bono
                        e['descuento'] = u_desc
                        break
                st.success("Estructura salarial actualizada.")
                st.rerun()
                
    # ----- DELETE -----
    with tab_delete:
        st.subheader("Dar de Baja de la Empresa")
        if st.session_state.ej4_empleados:
            opciones_del = {e['nombre']: e for e in st.session_state.ej4_empleados}
            seleccionado_del = st.selectbox("Selecciona empleado a retirar:", list(opciones_del.keys()))
            
            if st.button("Ejecutar Despido/Baja", type="primary"):
                st.session_state.ej4_empleados = [e for e in st.session_state.ej4_empleados if e['id'] != opciones_del[seleccionado_del]['id']]
                st.success(f"Se ha procesado la salida de {seleccionado_del}.")
                st.rerun()