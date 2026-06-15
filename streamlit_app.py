import streamlit as st
import pandas as pd

# Configuracion de la pestana
st.set_page_config(page_title="Ajuste Topográfico", page_icon="📐")

# Encabezado
st.title("📐 Calculadora de Ajuste Topográfico")
st.markdown("Basado en la minimización del error cuadrático usando cálculo diferencial: $f'(x) = 0$")
st.divider()

# Entrada de datos
n = st.number_input("¿Cuántas mediciones realizó en terreno?", min_value=2, max_value=20, value=5)
st.subheader("Ingrese las distancias observadas (en metros)")

mediciones = []
cols = st.columns(3) # Organiza los inputs en 3 columnas

for i in range(n):
    with cols[i % 3]:
        valor = st.number_input(f"Medición {i+1}", value=125.000, format="%.3f", key=f"med_{i}")
        mediciones.append(valor)

# Boton de calculo
if st.button("Calcular Ajuste por Mínimos Cuadrados", type="primary"):
    suma_L = sum(mediciones)
    valor_ajustado = suma_L / n

    st.divider()
    st.subheader("🎯 Resultados del Análisis Matemático")
    st.success(f"**Distancia Más Probable (Ajustada):** {valor_ajustado:.3f} metros")
    st.markdown(f"**Primera Derivada Formada:** $f'(x) = {2*n}x - {2*suma_L:.3f}$")
    
    # Calculo de residuos y tabla
    st.markdown("### Tabla de Residuos ($v_i$)")
    residuos_data = []
    suma_v2 = 0
    
    for i, med in enumerate(mediciones):
        v = valor_ajustado - med
        v2 = v**2
        suma_v2 += v2
        residuos_data.append({
            "Medición": f"L{i+1}", 
            "Distancia (m)": med, 
            "Residuo (v)": round(v, 4), 
            "v² (Error)": round(v2, 6)
        })
    
    df = pd.DataFrame(residuos_data)
    st.dataframe(df, use_container_width=True)
    st.info(f"**Suma de los residuos al cuadrado (Error Mínimo Total):** {suma_v2:.6f} m²")
