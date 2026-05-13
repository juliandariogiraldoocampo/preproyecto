import streamlit as st
import pandas as pd

ruta = 'data/gis.xlsx'
df = pd.read_excel(ruta, sheet_name=1)

st.dataframe(df)
st.text(df.info())
print(df.describe)