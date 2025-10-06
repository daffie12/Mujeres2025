import streamlit as st
import requests
import json

# 🔗 Coloca aquí el enlace RAW de tu archivo JSON en GitHub
# Ejemplo: "https://raw.githubusercontent.com/DafneAlvarez/mujeres2025/main/preguntas.json"
URL_JSON = "https://raw.githubusercontent.com/tu_usuario/tu_repositorio/main/preguntas.json"

# ---------------------------------------------------------------
# FUNCIÓN PARA CARGAR PREGUNTAS
# ---------------------------------------------------------------
@st.cache_data
def cargar_preguntas():
    try:
        response = requests.get(URL_JSON)
        response.raise_for_status()  # Verifica errores HTTP
        texto = response.text.strip()
        # Verifica que el texto sea JSON válido
        preguntas = json.loads(texto)
        if not isinstance(preguntas, list):
            raise ValueError("El JSON no contiene una lista válida de preguntas.")
        return preguntas
    except Exception as e:
        st.error(f"❌ Error al cargar preguntas desde GitHub: {e}")
        st.stop()

# ---------------------------------------------------------------
# CARGAR PREGUNTAS
# ---------------------------------------------------------------
preguntas = cargar_preguntas()

# ---------------------------------------------------------------
# CONFIGURAR VARIABLES DE SESIÓN
# ---------------------------------------------------------------
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "puntaje" not in st.session_state:
    st.session_state.puntaje = 0
if "respuesta_dada" not in st.session_state:
    st.session_state.respuesta_dada = False

# ---------------------------------------------------------------
# ENCABEZADO
# ---------------------------------------------------------------
st.title("🧠 Cuestionario: Percepción de la maternidad (18 a 35 años)")

# ---------------------------------------------------------------
# MOSTRAR PREGUNTA ACTUAL
# ---------------------------------------------------------------
if st.session_state.indice < len(preguntas):
    pregunta_actual = preguntas[st.session_state.indice]
    st.subheader(f"Pregunta {st.session_state.indice + 1} de {len(preguntas)}")
    st.write(pregunta_actual["pregunta"])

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

    if st.session_state.respuesta_dada:
        if st.button("Siguiente ➡️"):
            st.session_state.indice += 1
            st.session_state.respuesta_dada = False
            st.rerun()

# ---------------------------------------------------------------
# RESULTADO FINAL
# ---------------------------------------------------------------
else:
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
