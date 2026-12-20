import streamlit as st

st.set_page_config(page_title="MotionFit", layout="wide")

st.title("MotionFit")
st.write("Sistema de avaliação do movimento corporal")

st.sidebar.header("Dados do aluno")

nome = st.sidebar.text_input("Nome")
idade = st.sidebar.number_input("Idade", 18, 100)
altura = st.sidebar.number_input("Altura (cm)", 100, 230)
peso = st.sidebar.number_input("Peso (kg)", 30, 200)

st.sidebar.header("Avaliação")

avaliacao = st.sidebar.selectbox(
    "Tipo de avaliação",
    ["Joelho", "Quadril", "Ombro", "Cotovelo"]
)

st.header("Avaliação de " + avaliacao)

col1, col2, col3 = st.columns(3)

col1.metric("Sensor 1", "Não conectado")
col2.metric("Sensor 2", "Não conectado")
col3.metric("Sensor 3", "Não conectado")

st.button("Iniciar avaliação")
st.button("Finalizar avaliação")