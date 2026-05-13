import streamlit as st
import pandas as pd

# CARGA DE DATOS ==================================================
ruta = 'data/juan_diego.xlsx'
df = pd.read_excel(ruta, sheet_name='Mining Data')


# ANÁLISIS Y PROCESAMIENTO DE DATOS ============================================
concent_min = df['Grade_%'].min()
concent_max = df['Grade_%'].max()
prod_min = df['Production_tpd'].min()
prod_max = df['Production_tpd'].max()

df_location = df['Location'].value_counts().reset_index()




# VISUALIZACIÓN DE RESULTADOS ============================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric('Concentration Min', concent_min, '-5%', border=True)

with col2:
    st.metric('Concentration Max', concent_max, '5%', border=True)

with col3:
    st.metric('Production Min', prod_min, '$4.500', border=True)

with col4:
    st.metric('Production Max', prod_max, '-$2.700', border=True)


st.dataframe(df_location)