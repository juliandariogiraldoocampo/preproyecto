import streamlit as st
import pandas as pd

ruta = 'data/freedyalvaro.parquet'
df = pd.read_parquet(ruta)

st.dataframe(df)