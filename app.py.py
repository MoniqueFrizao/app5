
import streamlit as st
import json
import joblib
import pandas as pd

st.set_page_config(page_title="Bot de Entrevista com IA", layout="centered")
st.title("🤖 Entrevista Inteligente")

# Carregar perguntas
with open("src/interview_questions.json", "r", encoding="utf-8") as f:
    questions = json.load(f)

respostas = {}
st.subheader("Responda às perguntas abaixo:")

for categoria, perguntas in questions.items():
    st.markdown(f"### {categoria.capitalize()}")
    respostas[categoria] = []
    for pergunta in perguntas:
        resposta = st.text_area(pergunta, key=pergunta)
        respostas[categoria].append(resposta)

if st.button("Enviar Respostas"):
    st.success("Respostas enviadas com sucesso! Avaliação em andamento...")

    # Simulação de avaliação (pode ser substituída por modelo real)
    st.metric("Engajamento", "8.5 / 10")
    st.metric("Fit Cultural", "7.8 / 10")
    st.metric("Conhecimento Técnico", "9.2 / 10")
