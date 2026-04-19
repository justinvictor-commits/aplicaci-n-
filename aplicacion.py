import streamlit as st
import pandas as pd
import re
import itertools

# Configuración de la página
st.set_page_config(page_title="Calculadora Lógica 1/0", layout="centered")

st.title("🧮 Calculadora de Tablas de Verdad")
st.markdown("Variables actuales: **A** y **b**")

# Inicializar el estado de la expresión
if 'exp' not in st.session_state:
    st.session_state.exp = ""

def agregar(simbolo):
    st.session_state.exp += simbolo

def borrar():
    st.session_state.exp = ""

# --- INTERFAZ DE BOTONES ---
cols = st.columns(4)
with cols[0]: st.button("A", on_click=agregar, args=("A",), use_container_width=True)
with cols[1]: st.button("b", on_click=agregar, args=("b",), use_container_width=True)
with cols[2]: st.button("¬ NOT", on_click=agregar, args=("¬",), use_container_width=True)
with cols[3]: st.button("C", on_click=borrar, type="primary", use_container_width=True)

cols2 = st.columns(4)
with cols2[0]: st.button("∧ AND", on_click=agregar, args=("∧",), use_container_width=True)
with cols2[1]: st.button("∨ OR", on_click=agregar, args=("∨",), use_container_width=True)
with cols2[2]: st.button("→ IF", on_click=agregar, args=("→",), use_container_width=True)
with cols2[3]: st.button("↔ IFF", on_click=agregar, args=("↔",), use_container_width=True)

cols3 = st.columns(2)
with cols3[0]: st.button("(", on_click=agregar, args=("(",), use_container_width=True)
with cols3[1]: st.button(")", on_click=agregar, args=(")",), use_container_width=True)

st.text_input("Expresión:", value=st.session_state.exp, disabled=True)

# --- LÓGICA CON RE Y PANDAS ---
def evaluar_expresion(formula, a_val, b_val):
    # Reemplazo de variables
    res = formula.replace("A", str(a_val)).replace("b", str(b_val))
    
    # Reemplazos básicos
    res = res.replace("¬", " not ")
    res = res.replace("∧", " and ")
    res = res.replace("∨", " or ")
    
    # Condicional con RE: (A → B) => (not A or B)
    while "→" in res:
        res = re.sub(r'(\d|not\s\d|\(.+?\))\s*→\s*(\d|not\s\d|\(.+?\))', r'(not \1 or \2)', res)
    
    # Bicondicional
    res = res.replace("↔", " == ")
    
    try:
        return 1 if eval(res) else 0
    except:
        return "Error"

if st.button("GENERAR TABLA", use_container_width=True, type="secondary"):
    if st.session_state.exp:
        # Combinaciones para A y b
        combinaciones = list(itertools.product([1, 0], repeat=2))
        datos = []

        for val_a, val_b in combinaciones:
            res = evaluar_expresion(st.session_state.exp, val_a, val_b)
            datos.append({"A": val_a, "b": val_b, "Resultado": res})

        # Mostrar con Pandas
        df = pd.DataFrame(datos)
        st.subheader("Tabla Resultante:")
        st.table(df)
    else:
        st.error("La expresión está vacía.")

st.sidebar.caption("Usa 'streamlit run nombre_archivo.py' para ejecutar.")