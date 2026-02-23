import streamlit as st
import google.generativeai as genai
import os

# CONFIGURACIÓN DE SEGURIDAD
# Si usas Streamlit Cloud, guarda la llave en 'Secrets' con el nombre GEMINI_API_KEY
api_key = st.secrets.get("GEMINI_API_KEY") or "AIzaSyAnFyHpic9SWxhYhEVYWIm5Hb5SaWyoiC8"

if not api_key:
    st.error("Configuración faltante: API Key no detectada.")
else:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

# --- El resto del formulario se mantiene igual ---
st.title("🛡️ Diagnóstico de Ciberseguridad")
st.subheader("Soluciones Digitales Escamilla")

with st.form("cyber_audit"):
    # (Aquí van las 10 preguntas que definimos antes)
    q1 = st.radio("1. ¿Utilizan Autenticación de Doble Factor (MFA)?", ["Sí", "Solo en algunos", "No"])
    # ... [Resto de preguntas] ...
    
    submit_button = st.form_submit_button("Generar Diagnóstico Profesional")

if submit_button:
    # Lógica de Gemini...
    prompt = f"Analiza esta empresa con base en: MFA: {q1}, etc..."
    response = model.generate_content(prompt)
    st.markdown(response.text)
