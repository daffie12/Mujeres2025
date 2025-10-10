import streamlit as st
import pandas as pd

# --- CONFIGURACIÓN DE LA APP ---
st.set_page_config(page_title="Percepción de la Maternidad", page_icon="👩‍👧", layout="centered")
st.title("👩‍👧 Percepción de la Maternidad en Mujeres de 18 a 35 años")
st.write("Responde cada pregunta. Solo podrás avanzar si contestas correctamente.")

# --- DATOS EN EL CÓDIGO (no necesita GitHub) ---
preguntas_data = [
    {
        "pregunta": "¿Qué se entiende por “percepción de la maternidad”?",
        "opcion_a": "La cantidad de hijos que una mujer desea tener.",
        "opcion_b": "La forma en que una mujer comprende, valora y experimenta el hecho de ser madre.",
        "opcion_c": "El instinto biológico de las mujeres para cuidar.",
        "opcion_d": "Las expectativas sociales sobre las madres.",
        "respuesta_correcta": "b",
        "retroalimentacion": "La percepción implica cómo se interpreta y da significado a la maternidad."
    },
    {
        "pregunta": "¿Qué factor influye más en la percepción de la maternidad en mujeres jóvenes?",
        "opcion_a": "La cultura y los valores familiares.",
        "opcion_b": "La genética.",
        "opcion_c": "El clima.",
        "opcion_d": "La edad de sus padres.",
        "respuesta_correcta": "a",
        "retroalimentacion": "Los valores culturales y familiares moldean la percepción de la maternidad."
    },
    {
        "pregunta": "¿Cuál de las siguientes afirmaciones representa una percepción moderna de la maternidad?",
        "opcion_a": "La maternidad es el único propósito de la mujer.",
        "opcion_b": "Ser madre y tener una carrera profesional son compatibles.",
        "opcion_c": "Las mujeres deben ser madres antes de los 25 años.",
        "opcion_d": "La mujer sin hijos está incompleta.",
        "respuesta_correcta": "b",
        "retroalimentacion": "Refleja una visión contemporánea donde la maternidad puede equilibrarse con otros roles."
    },
    {
        "pregunta": "¿Qué influencia tienen las redes sociales en la percepción de la maternidad?",
        "opcion_a": "Ninguna, ya que no afectan las creencias personales.",
        "opcion_b": "Refuerzan estereotipos y también visibilizan nuevas formas de maternidad.",
        "opcion_c": "Solo muestran experiencias negativas.",
        "opcion_d": "Obligan a las mujeres a tener hijos.",
        "respuesta_correcta": "b",
        "retroalimentacion": "Las redes sociales difunden tanto modelos tradicionales como modernos de maternidad."
    },
    {
        "pregunta": "¿Qué representa una percepción negativa de la maternidad?",
        "opcion_a": "Ver la maternidad como un obstáculo para el desarrollo personal.",
        "opcion_b": "Considerarla una experiencia de aprendizaje.",
        "opcion_c": "Sentir orgullo por el rol materno.",
        "opcion_d": "Valorar el vínculo con los hijos.",
        "respuesta_correcta": "a",
        "retroalimentacion": "Se percibe como algo que limita la realización individual."
    },
    {
        "pregunta": "¿Por qué algunas mujeres retrasan la maternidad hoy en día?",
        "opcion_a": "Por falta de interés en los niños.",
        "opcion_b": "Por priorizar su desarrollo personal y profesional.",
        "opcion_c": "Porque está prohibido tener hijos jóvenes.",
        "opcion_d": "Por presión familiar.",
        "respuesta_correcta": "b",
        "retroalimentacion": "Las mujeres actuales valoran la planificación y la autonomía antes de ser madres."
    },
    {
        "pregunta": "¿Cuál es una característica común en mujeres de 18 a 35 años respecto a la maternidad?",
        "opcion_a": "Buscan combinar el rol materno con otros proyectos personales.",
        "opcion_b": "Consideran la maternidad una obligación moral.",
        "opcion_c": "No desean tener hijos nunca.",
        "opcion_d": "Creen que solo las madres casadas son buenas madres.",
        "respuesta_correcta": "a",
        "retroalimentacion": "Predomina una visión flexible que integra múltiples roles."
    },
    {
        "pregunta": "¿Qué papel juega la educación en la percepción de la maternidad?",
        "opcion_a": "Ninguno.",
        "opcion_b": "Incrementa la reflexión sobre cuándo y cómo ser madre.",
        "opcion_c": "Reduce el deseo de tener hijos.",
        "opcion_d": "Hace que las mujeres rechacen la maternidad.",
        "respuesta_correcta": "b",
        "retroalimentacion": "La educación promueve decisiones informadas y conscientes."
    },
    {
        "pregunta": "¿Qué percepción es más común en mujeres con empleo estable?",
        "opcion_a": "La maternidad como algo que puede planificarse.",
        "opcion_b": "Que los hijos llegan cuando 'deben llegar'.",
        "opcion_c": "Que no es necesario pensar en el futuro.",
        "opcion_d": "Que la maternidad es una carga impuesta.",
        "respuesta_correcta": "a",
        "retroalimentacion": "Las mujeres con estabilidad económica tienden a planificar la maternidad."
    },
    {
        "pregunta": "¿Qué refleja una percepción equilibrada de la maternidad?",
        "opcion_a": "Verla como una decisión personal, no una obligación.",
        "opcion_b": "Pensar que todas las mujeres deben ser madres.",
        "opcion_c": "Considerarla solo un deber social.",
        "opcion_d": "Rechazar totalmente la maternidad.",
        "respuesta_correcta": "a",
        "retroalimentacion": "Reconoce la libertad de elegir y respetar diversas formas de vida."
    }
]

data = pd.DataFrame(preguntas_data)

# --- INICIALIZAR VARIABLES ---
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "puntuacion" not in st.session_state:
    st.session_state.puntuacion = 0
if "respondido" not in st.session_state:
    st.session_state.respondido = False

# --- MOSTRAR PREGUNTA ACTUAL ---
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

# --- RESPUESTA ---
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

# --- AVANZAR ---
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

