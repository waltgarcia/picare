import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Picare",
    page_icon=":stethoscope:",
    layout="centered",
)

st.title("Picare")
st.caption("Prevencion y manejo de lesiones por presion con contenido por perfil de usuario")

profiles = {
    "Familiar de paciente": {
        "summary": "Guia clara para cuidado diario en casa y deteccion temprana de alertas.",
        "badges": ["Guia basada en evidencia", "Cuidado en casa"],
        "sections": [
            {
                "title": "Prevencion diaria recomendada",
                "items": [
                    "Revisa la piel al menos 1 vez al dia en sacro, talones, caderas, codos y orejas.",
                    "Si permanece en cama o silla, realiza cambios posturales frecuentes y personalizados.",
                    "No masajees zonas enrojecidas ni uses flotadores tipo dona en prominencias oseas.",
                    "Manten piel limpia, hidratada y protegida de humedad (incontinencia, sudor, exudado).",
                    "Cuida hidratacion y alimentacion; ante baja ingesta consulta soporte nutricional.",
                    "Manten talones descargados (sin apoyo directo continuo sobre el colchon).",
                ],
            },
            {
                "title": "Senales de alerta para consulta temprana",
                "items": [
                    "Enrojecimiento que no blanquea y no mejora al descargar presion.",
                    "Ampolla, piel morada/marron oscura, piel abierta o dolor localizado nuevo.",
                    "Mal olor, secrecion, calor local, fiebre o deterioro general.",
                ],
            },
            {
                "title": "Que esperar del equipo de salud",
                "items": [
                    "Valoracion integral de riesgo (movilidad, humedad, nutricion, perfusion y friccion/cizalla).",
                    "Plan de reposicionamiento y superficie de apoyo adaptado a cada paciente.",
                    "Registro de evolucion de la lesion (tamano, tejido, exudado y piel perilesional).",
                ],
            },
        ],
        "note": (
            "Contenido orientativo basado en recomendaciones internacionales "
            "(incluyendo GNEAUPP y consensos NPIAP/EPUAP/PPPIA). Debe aplicarse "
            "junto con indicacion clinica individual."
        ),
    },
    "Profesional de la salud": {
        "summary": "Resumen tecnico para valoracion clinica, clasificacion y continuidad asistencial.",
        "badges": ["Perfil clinico", "Alineado a guias internacionales"],
        "sections": [
            {
                "title": "Valoracion inicial estructurada",
                "items": [
                    "Riesgo: usar escala validada (Braden u otra) mas juicio clinico y reevaluacion periodica.",
                    "Piel y tejidos: inspeccion sistematica, dolor localizado, temperatura, edema e induracion.",
                    "Etiologia: presion, cizalla, humedad, friccion, dispositivos medicos y microclima.",
                    "Comorbilidades: perfusion, oxigenacion, diabetes, fragilidad, estado nutricional y movilidad.",
                ],
            },
            {
                "title": "Clasificacion y documentacion",
                "items": [
                    "Clasificar segun sistema internacional vigente: estadio 1-4, lesion tisular profunda y no clasificable.",
                    "No clasificar lesiones asociadas a humedad como lesion por presion sin correlacion etiologica.",
                    "Registrar L x A x P, tuneles/socavados, tipo de tejido, exudado, olor, dolor e infeccion.",
                ],
            },
            {
                "title": "Prevencion y tratamiento basados en guia",
                "items": [
                    "Reposicionamiento individualizado (sin esquema fijo universal), minimizando cizalla en movilizacion.",
                    "Superficies de apoyo segun nivel de riesgo y capacidad de redistribucion de presion.",
                    "Descarga de talones y proteccion de zonas de riesgo; considerar apositos profilacticos en alto riesgo.",
                    "Manejo de humedad y barrera cutanea; plan de continencia y control de microclima.",
                    "Tamizaje nutricional temprano e intervencion nutricional cuando este indicado.",
                    "Limpieza con soluciones no citotoxicas; desbridamiento segun perfusion, dolor y objetivos terapeuticos.",
                    "Antimicrobianos topicos/sistemicos solo ante sospecha o evidencia de infeccion.",
                ],
            },
            {
                "title": "Calidad asistencial y continuidad",
                "items": [
                    "Indicadores de proceso y resultado: incidencia, prevalencia, adherencia preventiva, tiempo de cicatrizacion.",
                    "Educacion a paciente/familia y traspaso estructurado entre niveles de atencion.",
                    "Revision de protocolo institucional conforme a actualizaciones internacionales y contexto local.",
                ],
            },
        ],
        "note": (
            "Resumen tecnico orientado por guias internacionales de lesiones por presion "
            "(GNEAUPP, NPIAP/EPUAP/PPPIA y adaptaciones regionales). Ajustar siempre "
            "a normativa local vigente."
        ),
    },
}

allowed_profiles = tuple(profiles.keys())

references = [
        "GNEAUPP: documentos tecnicos y recomendaciones para prevencion y tratamiento.",
        "NPIAP/EPUAP/PPPIA: consenso internacional para clasificacion y manejo de lesiones por presion.",
        "Protocolos institucionales locales: adaptar siempre a normativa vigente y contexto asistencial.",
]

medical_disclaimer = (
    "Disclaimer medico: esta aplicacion tiene un fin orientativo y educativo. "
    "No reemplaza una valoracion clinica integral ni la indicacion de un profesional de salud. "
    "Ante dudas, deterioro o signos de alarma, consulte de inmediato a su equipo tratante."
)

braden_questions = [
    {
        "name": "Percepcion sensorial",
        "key": "braden_percepcion",
        "options": {
            "Completamente limitada (1)": 1,
            "Muy limitada (2)": 2,
            "Ligeramente limitada (3)": 3,
            "Sin limitacion (4)": 4,
        },
    },
    {
        "name": "Humedad",
        "key": "braden_humedad",
        "options": {
            "Constantemente humeda (1)": 1,
            "A menudo humeda (2)": 2,
            "Ocasionalmente humeda (3)": 3,
            "Raramente humeda (4)": 4,
        },
    },
    {
        "name": "Actividad",
        "key": "braden_actividad",
        "options": {
            "Encamado (1)": 1,
            "En silla (2)": 2,
            "Camina ocasionalmente (3)": 3,
            "Camina frecuentemente (4)": 4,
        },
    },
    {
        "name": "Movilidad",
        "key": "braden_movilidad",
        "options": {
            "Completamente inmovil (1)": 1,
            "Muy limitada (2)": 2,
            "Ligeramente limitada (3)": 3,
            "Sin limitacion (4)": 4,
        },
    },
    {
        "name": "Nutricion",
        "key": "braden_nutricion",
        "options": {
            "Muy pobre (1)": 1,
            "Probablemente inadecuada (2)": 2,
            "Adecuada (3)": 3,
            "Excelente (4)": 4,
        },
    },
    {
        "name": "Friccion y cizalla",
        "key": "braden_friccion",
        "options": {
            "Problema importante (1)": 1,
            "Problema potencial (2)": 2,
            "Sin problema aparente (3)": 3,
        },
    },
]

norton_questions = [
    {
        "name": "Condicion fisica",
        "key": "norton_fisica",
        "options": {
            "Muy mala (1)": 1,
            "Mala (2)": 2,
            "Regular (3)": 3,
            "Buena (4)": 4,
        },
    },
    {
        "name": "Estado mental",
        "key": "norton_mental",
        "options": {
            "Estupor/coma (1)": 1,
            "Confuso (2)": 2,
            "Apatetico (3)": 3,
            "Alerta (4)": 4,
        },
    },
    {
        "name": "Actividad",
        "key": "norton_actividad",
        "options": {
            "En cama (1)": 1,
            "En silla (2)": 2,
            "Camina con ayuda (3)": 3,
            "Ambulante (4)": 4,
        },
    },
    {
        "name": "Movilidad",
        "key": "norton_movilidad",
        "options": {
            "Inmovil (1)": 1,
            "Muy limitada (2)": 2,
            "Ligeramente limitada (3)": 3,
            "Completa (4)": 4,
        },
    },
    {
        "name": "Incontinencia",
        "key": "norton_incontinencia",
        "options": {
            "Doble incontinencia (1)": 1,
            "Urinaria (2)": 2,
            "Ocasional (3)": 3,
            "Continente (4)": 4,
        },
    },
]


def set_defaults() -> None:
    if "selected_profile" not in st.session_state:
        st.session_state.selected_profile = None
    if "search_term" not in st.session_state:
        st.session_state.search_term = ""
    if "risk_model" not in st.session_state:
        st.session_state.risk_model = "Braden"


def set_profile(profile_name: str) -> None:
    if profile_name in allowed_profiles:
        st.session_state.selected_profile = profile_name
    else:
        st.session_state.selected_profile = None


def get_selected_profile() -> str | None:
    current = st.session_state.get("selected_profile")
    if current in allowed_profiles:
        return current

    st.session_state.selected_profile = None
    return None


def normalize_term(raw_term: str) -> str:
    return (raw_term or "").strip().lower()[:80]


def collect_filtered_items(profile: dict, term: str) -> tuple[int, int]:
    visible_items = 0
    total_items = 0
    for section in profile["sections"]:
        section_items = section["items"]
        total_items += len(section_items)
        if term:
            visible_items += len(
                [item for item in section_items if term in item.lower() or term in section["title"].lower()]
            )
        else:
            visible_items += len(section_items)
    return visible_items, total_items


def render_profile_selector() -> None:
    st.subheader("Selecciona tu perfil")
    st.write("Elige el tipo de usuario para ajustar el nivel de detalle de la informacion.")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("Familiar de paciente")
            st.write(profiles["Familiar de paciente"]["summary"])
            st.write("Ideal para cuidado diario y deteccion temprana en casa.")
            if st.button("Entrar como familiar", use_container_width=True):
                set_profile("Familiar de paciente")
                st.rerun()

    with col2:
        with st.container(border=True):
            st.subheader("Profesional de la salud")
            st.write(profiles["Profesional de la salud"]["summary"])
            st.write("Ideal para valoracion tecnica, registro y continuidad asistencial.")
            if st.button("Entrar como profesional", use_container_width=True):
                set_profile("Profesional de la salud")
                st.rerun()


def render_profile_header(profile_name: str, profile: dict) -> None:
    st.caption("Perfil activo")

    left, right = st.columns([4, 1])
    with left:
        st.subheader(profile_name)
        st.write(profile["summary"])
        st.write(" | ".join(profile["badges"]))
    with right:
        st.write("")
        st.write("")
        if st.button("Cambiar", use_container_width=True):
            set_profile("")
            st.rerun()


def render_quick_checklist(profile_name: str, profile: dict) -> None:
    st.markdown("### Checklist rapido")

    if profile_name == "Familiar de paciente":
        checklist_items = [
            "Revise piel en zonas de apoyo hoy",
            "Realice cambios posturales planificados",
            "Controle humedad de la piel",
            "Observe senales de alerta",
        ]
    else:
        checklist_items = [
            "Reevalua riesgo y plan preventivo",
            "Actualiza clasificacion y medicion de lesion",
            "Confirma plan de superficie de apoyo y descarga",
            "Documenta evolucion y educacion a familia",
        ]

    completed = 0
    for idx, item in enumerate(checklist_items):
        key = f"check_{profile_name}_{idx}"
        if st.checkbox(item, key=key):
            completed += 1

    progress = completed / len(checklist_items)
    st.progress(progress, text=f"Progreso diario: {completed}/{len(checklist_items)}")


def render_profile_content(profile_name: str, profile: dict) -> None:
    tabs = st.tabs(["Resumen", "Detalle", "Riesgo y recambios", "Referencias"])

    with tabs[0]:
        total_sections = len(profile["sections"])
        total_items = sum(len(section["items"]) for section in profile["sections"])
        metric_1, metric_2, metric_3 = st.columns(3)
        metric_1.metric("Secciones", total_sections)
        metric_2.metric("Puntos practicos", total_items)
        metric_3.metric("Perfil", "Familiar" if profile_name.startswith("Familiar") else "Profesional")

        render_quick_checklist(profile_name, profile)
        st.info(profile["note"])

    with tabs[1]:
        search_raw = st.text_input(
            "Filtrar contenido por palabra clave",
            value=st.session_state.search_term,
            placeholder="Ejemplo: talones, clasificacion, nutricion",
        )
        st.session_state.search_term = normalize_term(search_raw)
        term = st.session_state.search_term

        visible_items, total_items = collect_filtered_items(profile, term)
        if term:
            st.caption(f"Mostrando {visible_items} de {total_items} recomendaciones para: '{term}'")
        else:
            st.caption(f"Mostrando {total_items} recomendaciones")

        for section in profile["sections"]:
            section_title = section["title"]
            section_items = section["items"]
            if term:
                filtered_items = [
                    item
                    for item in section_items
                    if term in item.lower() or term in section_title.lower()
                ]
            else:
                filtered_items = section_items

            if not filtered_items:
                continue

            with st.expander(section_title, expanded=("alerta" in section_title.lower())):
                for item in filtered_items:
                    st.write(f"- {item}")

    with tabs[2]:
        render_risk_and_repositioning(profile_name)

    with tabs[3]:
        st.markdown("### Fuentes recomendadas")
        for ref in references:
            st.write(f"- {ref}")


def classify_braden(score: int) -> tuple[str, int, list[str]]:
    if score <= 9:
        return (
            "Riesgo muy alto",
            1,
            [
                "Recambio postural cada 1 hora (o antes si hay dolor o enrojecimiento persistente).",
                "Superficie especializada de redistribucion de presion y descarga estricta de talones.",
                "Vigilancia de piel en cada turno y plan nutricional intensivo.",
            ],
        )
    if score <= 12:
        return (
            "Riesgo alto",
            2,
            [
                "Recambio postural cada 2 horas en cama y alivio de presion frecuente en silla.",
                "Uso de protecciones cutaneas y control estricto de humedad.",
                "Reevaluacion de riesgo diaria o ante cambios clinicos.",
            ],
        )
    if score <= 14:
        return (
            "Riesgo moderado",
            2,
            [
                "Recambio postural cada 2 horas y educacion activa a cuidador/familia.",
                "Barreras de piel y soporte para nutricion/hidratacion.",
                "Control de friccion y cizalla en movilizaciones.",
            ],
        )
    if score <= 18:
        return (
            "Riesgo leve",
            3,
            [
                "Recambio postural cada 3 horas segun tolerancia y estado clinico.",
                "Inspeccion diaria de zonas de apoyo y refuerzo educativo.",
                "Mantener movilizacion y descarga de prominencias oseas.",
            ],
        )
    return (
        "Riesgo bajo",
        4,
        [
            "Mantener movilizacion regular y autoalivio de presion.",
            "Control diario de piel, hidratacion y nutricion.",
            "Revaluar con escala si hay cambios funcionales o clinicos.",
        ],
    )


def classify_norton(score: int) -> tuple[str, int, list[str]]:
    if score <= 9:
        return (
            "Riesgo muy alto",
            1,
            [
                "Recambio postural cada 1 hora con supervison estrecha.",
                "Superficie de apoyo avanzada y descarga de talones continua.",
                "Reevaluacion frecuente y vigilancia de signos de lesion profunda.",
            ],
        )
    if score <= 12:
        return (
            "Riesgo alto",
            2,
            [
                "Recambio postural cada 2 horas y plan de movilizacion asistida.",
                "Control de humedad e incontinencia con barreras de piel.",
                "Reevaluar riesgo a diario y ajustar superficie de apoyo.",
            ],
        )
    if score <= 14:
        return (
            "Riesgo moderado",
            2,
            [
                "Recambio postural cada 2 horas con tecnicas de baja cizalla.",
                "Monitorear piel por turno y educar al cuidador en alarma temprana.",
                "Optimizar hidratacion, aporte proteico y movilidad funcional.",
            ],
        )
    return (
        "Riesgo bajo",
        3,
        [
            "Movilizacion regular y cambios cada 3 horas segun tolerancia.",
            "Inspeccion diaria de piel y reevaluacion ante deterioro funcional.",
            "Mantener medidas preventivas basicas y educacion continua.",
        ],
    )


def position_plan(hours: int) -> list[str]:
    if hours <= 1:
        return [
            "Supino con talones descargados",
            "Lateral 30 grados derecho",
            "Supino",
            "Lateral 30 grados izquierdo",
        ]
    if hours == 2:
        return [
            "Supino con microcambios",
            "Lateral 30 grados derecho",
            "Supino",
            "Lateral 30 grados izquierdo",
        ]
    return [
        "Supino o semi-Fowler bajo",
        "Lateral 30 grados derecho",
        "Lateral 30 grados izquierdo",
    ]


def render_notifications_block(interval_hours: int, positions: list[str]) -> None:
    st.markdown("#### Notificaciones web de recambio")
    st.write(
        "Si activas esta opcion, el navegador puede enviar un recordatorio cada intervalo sugerido "
        "con la posicion recomendada para el siguiente cambio."
    )

    if not st.checkbox("Activar notificaciones web por recambio", key="enable_web_notifications"):
        return

    interval_ms = max(interval_hours, 1) * 60 * 60 * 1000
    sequence_js = "[" + ",".join([f'\"{pos}\"' for pos in positions]) + "]"

    components.html(
        f"""
        <div style=\"font-family: sans-serif; padding: 0.5rem 0;\">
          <strong>Notificaciones activas:</strong> cada {interval_hours} hora(s).
        </div>
        <script>
          const intervalMs = {interval_ms};
          const sequence = {sequence_js};
          let idx = 0;

          function sendReminder() {{
            if (!('Notification' in window)) {{
              return;
            }}
            const nextPosition = sequence[idx % sequence.length];
            idx += 1;
            new Notification('Picare - Recambio sugerido', {{
              body: `Realizar recambio ahora. Posicion sugerida: ${{nextPosition}}.`,
              tag: 'picare-recambio',
              renotify: true
            }});
          }}

          async function initNotifications() {{
            if (!('Notification' in window)) {{
              return;
            }}

            if (Notification.permission === 'default') {{
              await Notification.requestPermission();
            }}

            if (Notification.permission === 'granted') {{
              sendReminder();
              setInterval(sendReminder, intervalMs);
            }}
          }}

          initNotifications();
        </script>
        """,
        height=120,
    )


def render_professional_wound_guidance() -> None:
    st.markdown("#### Cuidado orientativo de lesiones por presion")
    st.write("Para lesiones grado 1:")
    st.write("- Proteger la piel y disminuir presion en la zona.")
    st.write("- Movilizar al paciente y optimizar microclima/humedad.")
    st.write("- Considerar espumas profilacticas (ejemplos comerciales: Mepilex Border, Allevyn) segun disponibilidad local.")

    st.write("Para lesiones grado 2, 3 y 4:")
    st.write("- Limpiar la herida con solucion adecuada no citotoxica.")
    st.write("- Desbridar tejido no viable, preferentemente enzimatico o autolitico si esta indicado.")
    st.write("- Usar antimicrobiano topico cuando haya sospecha o evidencia de colonizacion critica/infeccion (ejemplos: plata ionica, PHMB, yodo cadexomero).")
    st.write("- Utilizar espuma para manejo de exudado y reduccion de presion, junto con descarga y recambio postural.")


def render_risk_and_repositioning(profile_name: str) -> None:
    st.markdown("### Valoracion de riesgo y recambios")
    st.write(
        "Completa un cuestionario para estimar riesgo con escala Braden o Norton y obtener "
        "recomendaciones especificas de prevencion."
    )

    model = st.radio(
        "Escala de valoracion",
        ["Braden", "Norton"],
        horizontal=True,
        key="risk_model",
    )

    if model == "Braden":
        total = 0
        st.markdown("#### Cuestionario Braden")
        for question in braden_questions:
            labels = list(question["options"].keys())
            selected = st.selectbox(question["name"], labels, key=question["key"])
            total += question["options"][selected]

        risk_label, recambio_horas, recommendations = classify_braden(total)
        score_caption = "Puntaje Braden (6-23)"
    else:
        total = 0
        st.markdown("#### Cuestionario Norton")
        for question in norton_questions:
            labels = list(question["options"].keys())
            selected = st.selectbox(question["name"], labels, key=question["key"])
            total += question["options"][selected]

        risk_label, recambio_horas, recommendations = classify_norton(total)
        score_caption = "Puntaje Norton (5-20)"

    m1, m2, m3 = st.columns(3)
    m1.metric(score_caption, total)
    m2.metric("Nivel de riesgo", risk_label)
    m3.metric("Recambio sugerido", f"Cada {recambio_horas} h")

    st.markdown("#### Recomendaciones segun puntaje")
    for recommendation in recommendations:
        st.write(f"- {recommendation}")

    positions = position_plan(recambio_horas)
    st.markdown("#### Posiciones sugeridas de recambio")
    for idx, position in enumerate(positions, start=1):
        st.write(f"{idx}. {position}")

    render_notifications_block(recambio_horas, positions)

    if profile_name == "Profesional de la salud":
        render_professional_wound_guidance()

    st.warning(medical_disclaimer)


set_defaults()

current_profile = get_selected_profile()

if current_profile is None:
    render_profile_selector()
else:
    profile_name = current_profile
    profile = profiles[profile_name]
    render_profile_header(profile_name, profile)
    render_profile_content(profile_name, profile)
