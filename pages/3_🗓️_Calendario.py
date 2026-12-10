import streamlit as st
import utils
import pandas as pd

st.set_page_config(
    page_title="Calendario",
    page_icon="🗓️",
    layout="wide"
)

# Cargar CSS
def load_css():
    try:
        with open("style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass
load_css()
utils.ensure_content()

# --- Lógica de la Página ---
if 'logged_in' not in st.session_state or not st.session_state['logged_in']:
    st.warning("Debes iniciar sesión para ver el calendario.")
    st.stop()
else:
    import vista_comun
    vista_comun.aviso_vista_estudiante()
    st.title("🗓️ Calendario Unificado")
    st.write("Aquí puedes ver todas tus fechas importantes: clases en vivo, fechas límite y tutorías.")
    
    visibles = {c["course_id"] for c in utils.cursos_visibles()}
    events = [e for e in utils.get_all_calendar_events() if e["course_id"] in visibles]
    
    if not events:
        st.info("No hay eventos en el calendario.")
    else:
        # Convertir a DataFrame de Pandas para mejor visualización
        try:
            df = pd.DataFrame(events)
            
            # Unir con nombres de cursos para claridad
            courses = utils.cursos_visibles()
            courses_df = pd.DataFrame(courses)[['course_id', 'title']]
            courses_df = courses_df.rename(columns={'title': 'Curso'})
            
            df = pd.merge(df, courses_df, on='course_id', how='left')
            df['Curso'] = df['Curso'].fillna('General')
            
            # Formatear
            df = df.rename(columns={
                'title': 'Evento',
                'event_date': 'Fecha',
                'event_type': 'Tipo'
            })
            
            # Reordenar columnas
            df = df[['Fecha', 'Evento', 'Tipo', 'Curso']]
            
            # Ordenar por fecha
            df['Fecha'] = pd.to_datetime(df['Fecha'])
            df = df.sort_values(by='Fecha')
            
            st.write("### Próximos Eventos")
            
            # Usar st.data_editor para una vista de tabla moderna
            st.dataframe(
                df,
                width="stretch",
                hide_index=True,
                column_config={
                    "Fecha": st.column_config.DatetimeColumn(
                        "Fecha",
                        format="YYYY-MM-DD HH:mm",
                    )
                }
            )

        except Exception as e:
            st.error(f"No se pudo mostrar el calendario: {e}")
            st.json(events) # Mostrar datos crudos en caso de error
