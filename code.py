import streamlit as st
import requests
import json

# URL del archivo JSON en GitHub (usa el enlace RAW)
URL_JSON = "https://raw.githubusercontent.com/tu_usuario/tu_repositorio/main/preguntas.json"

@st.cache_data
def cargar_preguntas():
    response = requests.get(URL_JSON)
    return json.loads(response.text)

# Carga de datos
preguntas = cargar_preguntas()

# Variables de sesión
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "puntaje" not in st.session_state:
    st.session_state.puntaje = 0
if "respuesta_dada" not in st.session_state:
    st.session_state.respuesta_dada = False

st.title("🧠 Cuestionario: Percepción de la maternidad (18 a 35 años)")

# Verificar si hay preguntas restantes
if st.session_state.indice < len(preguntas):
    pregunta_actual = preguntas[st.session_state.indice]
    st.subheader(f"Pregunta {st.session_state.indice + 1} de {len(preguntas)}")
    st.write(pregunta_actual["pregunta"])

    # Mostrar opciones
    opcion = st.radio(
        "Selecciona una opción:",
        pregunta_actual["opciones"],
        index=None,
        key=f"pregunta_{st.session_state.indice}"
    )

    if st.button("Responder"):
        if opcion is not None:
            correcta = pregunta_actual["opciones"][pregunta_actual["respuesta_correcta"]]
            if opcion == correcta:
                st.success("✅ ¡Correcto!")
                st.session_state.puntaje += 1
            else:
                st.error(f"❌ Incorrecto. La respuesta correcta es: {correcta}")
            st.info(f"💡 {pregunta_actual['retroalimentacion']}")
            st.session_state.respuesta_dada = True
        else:
            st.warning("Por favor selecciona una opción antes de continuar.")

    # Botón para pasar a la siguiente
    if st.session_state.respuesta_dada:
        if st.button("Siguiente pregunta ➡️"):
            st.session_state.indice += 1
            st.session_state.respuesta_dada = False
            st.rerun()

else:
    # Resultado final
    st.success("🎉 ¡Has completado el cuestionario!")
    total = len(preguntas)
    st.metric("Puntaje final", f"{st.session_state.puntaje} / {total}")
    porcentaje = (st.session_state.puntaje / total) * 100
    st.write(f"Tu porcentaje de aciertos es: **{porcentaje:.2f}%**")

    if st.button("Reiniciar 🌀"):
        st.session_state.indice = 0
        st.session_state.puntaje = 0
        st.session_state.respuesta_dada = False
        st.rerun()
