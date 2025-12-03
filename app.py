import streamlit as st
import pandas as pd
import numpy as np
import math

st.title("Calculador de IMC")
col1, col2 = st.columns(2)
peso = col1.number_input("Peso", min_value=30, value=80)
altura = col2.number_input("Altura", min_value=1.00, value=1.70)


imc = round(peso / (altura ** 2), 2)
st.write("### Resultados")
col1, col2, col3 = st.columns(3)
col1.metric(label="Peso", value=peso)
col2.metric(label="Altura", value=altura)
col3.metric(label="Imc", value=imc)

pessoa = [peso, altura, imc]

df = pd.DataFrame([{"Peso": peso, "Altura": altura, "IMC": imc}])

st.write("### Gráfico")
st.line_chart(df)