# picare

Web app for pressure injury prevention and treatment support.

## Current version (Streamlit)

The app is now implemented as a Streamlit webapp with:

- Initial profile selection menu.
- Differentiated content for:
	- Family caregiver (`Familiar de paciente`).
	- Healthcare professional (`Profesional de la salud`).
- A `Cambiar perfil` action.
- Clinical content aligned with international guidance (GNEAUPP and NPIAP/EPUAP/PPPIA consensus references).

## Run locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the app:

```bash
streamlit run app.py
```

3. Open the local URL shown by Streamlit (usually `http://localhost:8501`).

## Security notes

The current Streamlit implementation avoids unsafe HTML rendering and uses controlled, predefined content blocks.

Implemented hardening in this Streamlit model:

- Strict allowlist validation for selected profile values from `st.session_state`.
- Defensive reset of unexpected session values to avoid invalid state access.
- Safer rendering path for dynamic text sections (no `unsafe_allow_html` usage).
- Streamlit server security settings in `.streamlit/config.toml`:
	- `enableXsrfProtection = true`
	- `enableCORS = true`
	- `enableWebsocketCompression = true`
	- `toolbarMode = "viewer"`
	- `gatherUsageStats = false`

For production deployments, still apply hardening at infrastructure level:

- Reverse proxy with HTTPS/TLS.
- Security headers at server/proxy level (`Content-Security-Policy`, `X-Content-Type-Options`, `Strict-Transport-Security`, `Permissions-Policy`).
- SAST and dependency scanning in CI.
- Input validation/sanitization for any future user-generated data.

Notes:

- Streamlit does not let this app set HTTP response headers directly; enforce headers at the ingress/reverse proxy layer.

## UX/UI audit and improvements

Main usability findings (before redesign):

- Profile selection lacked visual guidance and decision support.
- Information density was high with limited navigation once profile was selected.
- No way to focus content by keyword, causing cognitive overload in longer sections.
- No "quick action" mechanism for daily use workflow.

Implemented UX/UI improvements:

- Improved onboarding with clearer profile cards and role summaries.
- Added structured information architecture with tabs:
	- `Resumen`
	- `Detalle`
	- `Referencias`
- Added quick checklist with progress indicator for task-oriented use.
- Added keyword filter to narrow recommendations in long clinical content.
- Added summary metrics (`Secciones`, `Puntos practicos`, profile type) to improve orientation.
- Applied consistent visual theme in `.streamlit/config.toml` for better readability and hierarchy.

## Security audit after UX changes

Post-redesign checks and controls:

- Kept strict profile allowlist validation in session state.
- Preserved XSRF and CORS protections in Streamlit server config.
- Confirmed no use of `unsafe_allow_html` in the final app implementation.
- Preserved controlled-content rendering (no user-generated HTML/JS execution path).

Residual security recommendations (production):

- Enforce HTTPS and security headers at reverse proxy.
- Add dependency pinning and periodic vulnerability scanning.
- Add audit logging if patient-specific workflows are incorporated in future versions.
