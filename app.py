import streamlit as st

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


def set_defaults() -> None:
        if "selected_profile" not in st.session_state:
                st.session_state.selected_profile = None
        if "search_term" not in st.session_state:
                st.session_state.search_term = ""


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
    tabs = st.tabs(["Resumen", "Detalle", "Referencias"])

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
        st.markdown("### Fuentes recomendadas")
        for ref in references:
            st.write(f"- {ref}")


set_defaults()

current_profile = get_selected_profile()

if current_profile is None:
    render_profile_selector()
else:
    profile_name = current_profile
    profile = profiles[profile_name]
    render_profile_header(profile_name, profile)
    render_profile_content(profile_name, profile)
