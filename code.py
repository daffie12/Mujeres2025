import streamlit as st

# ---------------------------------------------------------------
# PREGUNTAS (ya incluidas en el código)
# ---------------------------------------------------------------
preguntas = [
    {
        "pregunta": "¿Qué se entiende por “percepción de la maternidad”?",
        "opciones": [
            "La cantidad de hijos que una mujer desea tener.",
            "La forma en que las mujeres interpretan, valoran y significan la experiencia de ser madre.",
            "Las responsabilidades económicas de las madres.",
            "El instinto biológico de protección."
        ],
        "respuesta_correcta": 1,
        "retroalimentacion": "La percepción implica una construcción subjetiva y social de lo que significa la maternidad."
    },
    {
        "pregunta": "¿Qué factor influye más en la percepción de la maternidad según estudios psicológicos y socioculturales?",
        "opciones": [
            "El nivel educativo.",
            "Las experiencias previas con figuras maternas.",
            "La edad biológica.",
            "La situación económica."
        ],
        "respuesta_correcta": 1,
        "retroalimentacion": "Las experiencias personales con la figura materna modelan las creencias y actitudes hacia la maternidad."
    },
    {
        "pregunta": "¿Cómo suelen percibir la maternidad las mujeres jóvenes (18-25 años)?",
        "opciones": [
            "Como un logro social inmediato.",
            "Como una carga o limitante en su desarrollo personal.",
            "Como una obligación biológica.",
            "Como una experiencia espiritual universal."
        ],
        "respuesta_correcta": 1,
        "retroalimentacion": "En ese rango de edad, muchas mujeres priorizan estudios o desarrollo personal, y ven la maternidad como algo que puede posponerse."
    },
    {
        "pregunta": "¿Qué representa la maternidad para la mayoría de mujeres entre 26 y 35 años, según investigaciones sociales?",
        "opciones": [
            "Una imposición cultural.",
            "Una decisión planificada y reflexiva.",
            "Un deber moral.",
            "Una etapa obligatoria de la vida."
        ],
        "respuesta_correcta": 1,
        "retroalimentacion": "En este rango, muchas mujeres consideran la maternidad como una elección consciente, no una obligación."
    },
    {
        "pregunta": "¿Qué papel juegan los medios de comunicación en la percepción de la maternidad?",
        "opciones": [
            "Ninguno, porque las ideas vienen solo de la familia.",
            "Refuerzan estereotipos sobre el “ideal de madre perfecta”.",
            "Promueven solo la maternidad adolescente.",
            "Desalientan la maternidad en todos los contextos."
        ],
        "respuesta_correcta": 1,
        "retroalimentacion": "Los medios suelen mostrar modelos idealizados de maternidad que influyen en cómo las mujeres se perciben a sí mismas."
    },
    {
        "pregunta": "¿Cuál de los siguientes factores puede generar ambivalencia en la percepción de la maternidad?",
        "opciones": [
            "La presión social y los deseos personales en conflicto.",
            "La falta de pareja estable únicamente.",
            "El nivel de ingresos alto.",
            "La edad exacta en la que se tiene el primer hijo."
        ],
        "respuesta_correcta": 0,
        "retroalimentacion": "La ambivalencia surge cuando hay choque entre lo que la sociedad espera y lo que la mujer desea."
    },
    {
        "pregunta": "Desde una perspectiva psicológica, la percepción de la maternidad se relaciona con:",
        "opciones": [
            "La autoimagen y el sentido de identidad.",
            "Los gustos culinarios.",
            "La genética exclusivamente.",
            "La orientación política."
        ],
        "respuesta_correcta": 0,
        "retroalimentacion": "La maternidad impacta directamente en cómo la mujer se percibe a sí misma y redefine su identidad."
    },
    {
        "pregunta": "¿Qué variable sociocultural suele modificar la percepción de la maternidad moderna?",
        "opciones": [
            "El acceso a métodos anticonceptivos.",
            "La religión como única guía.",
            "La herencia biológica.",
            "El nivel de testosterona."
        ],
        "respuesta_correcta": 0,
        "retroalimentacion": "El acceso a anticonceptivos permite planificar y decidir cuándo ser madre, transformando la percepción de la maternidad."
    },
    {
        "pregunta": "¿Cómo influye la independencia económica en la percepción de la maternidad?",
        "opciones": [
            "Permite que la maternidad se vea como una elección y no una obligación.",
            "Provoca rechazo hacia la maternidad.",
            "No tiene influencia alguna.",
            "Obliga a postergar la maternidad."
        ],
        "respuesta_correcta": 0,
        "retroalimentacion": "La autonomía económica brinda libertad para decidir si se desea o no ser madre."
    },
    {
        "pregunta": "¿Qué enfoque teórico ayuda a entender cómo las mujeres construyen su percepción de la maternidad?",
        "opciones":
