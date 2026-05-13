import streamlit as st
import pandas as pd

ruta = 'data/carolina.h5'
df = pd.read_hdf(ruta)

st.dataframe(df)

