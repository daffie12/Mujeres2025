import streamlit as st
import pandas as pd
import requests

# --- CONFIGURACIÓN DE LA APP ---
st.set_page_config(page_title="Percepción de la Maternidad", page_icon="👩‍👧", layout="centered")

st.title("👩‍👧 Percepción de la Maternidad en Mujeres de 18 a 35 años")
st.write("Responde cada pregunta. Solo podrás avanzar si respondes correctamente.")

# --- CARGA DE DATOS DESDE GITHUB ---
# Ejemplo de URL cruda de un archivo CSV o JSON en GitHub
# (cambia la URL por la de tu archivo)
github_url = "https://raw.githubusercontent.com/usuario/repositorio/main/preguntas_maternidad.csv"

# Si tus datos están en CSV:
@st.cache_data
def load_data(url):
    if url.endswith(".csv"):
        return pd.read_csv(url)
    elif url.endswith(".json"):
        return pd.read_json(url)
    else:
        st.error("Formato de archivo no compatible. Usa CSV o JSON.")
        return None

data = load_data(github_url)

if data is not None:
    # Asegura que las columnas sean correctas
    # Estructura esperada: "pregunta", "opcion_a", "opcion_b", "opcion_c", "opcion_d", "respuesta_correcta", "retroalimentacion"
    required_cols = {"pregunta", "opcion_a", "opcion_b", "opcion_c", "opcion_d", "respuesta_correcta", "retroalimentacion"}
    if not required_cols.issubset(data.columns):
        st.error(f"El archivo debe tener las columnas: {required_cols}")
    else:
        # --- INICIALIZACIÓN DE VARIABLES DE ESTADO ---
        if "indice" not in st.session_state:
            st.session_state.indice = 0
        if "puntuacion" not in st.session_state:
            st.session_state.puntuacion = 0
        if "respondido" not in st.session_state:
            st.session_state.respondido = False

        total_preguntas = len(data)
        pregunta_actual = data.iloc[st.session_state.indice]

        st.subheader(f"Pregunta {st.session_state.indice + 1} de {total_preguntas}")
        st.write(pregunta_actual["pregunta"])

        opciones = [
            ("a", pregunta_actual["opcion_a"]),
            ("b", pregunta_actual["opcion_b"]),
            ("c", pregunta_actual["opcion_c"]),
            ("d", pregunta_actual["opcion_d"])
        ]

        seleccion = st.radio("Selecciona tu respuesta:", opciones, format_func=lambda x: x[1], index=None)

        if st.button("Responder"):
            if seleccion:
                st.session_state.respondido = True
                if seleccion[0] == pregunta_actual["respuesta_correcta"]:
                    st.success("✅ ¡Correcto!")
                    st.info(pregunta_actual["retroalimentacion"])
                    st.session_state.puntuacion += 1
                else:
                    st.error("❌ Incorrecto.")
                    st.warning(f"La respuesta correcta era: **{pregunta_actual['respuesta_correcta'].upper()}** - {dict(opciones)[pregunta_actual['respuesta_correcta']]}")
                    st.info(pregunta_actual["retroalimentacion"])
            else:
                st.warning("Por favor, selecciona una respuesta antes de continuar.")

        if st.session_state.respondido:
            if st.button("Siguiente pregunta ➡️"):
                st.session_state.respondido = False
                if st.session_state.indice < total_preguntas - 1:
                    st.session_state.indice += 1
                else:
                    st.success("🎉 Has completado todas las preguntas.")
                    st.balloons()
                    st.write(f"Tu puntaje final es: **{st.session_state.puntuacion} / {total_preguntas}**")
                    if st.button("🔄 Reiniciar"):
                        st.session_state.indice = 0
                        st.session_state.puntuacion = 0
                        st.session_state.respondido = False
else:
    st.warning("No se pudieron cargar los datos desde GitHub. Verifica la URL o el formato del archivo.")
