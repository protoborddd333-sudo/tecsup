import streamlit as st

st.set_page_config(
    page_title="Concentración de calificaciones - Demo",
    layout="wide"
)

# =========================
# DATOS CONFIGURABLES
# =========================

PESOS_PRACTICO = [0.12, 0.12, 0.12, 0.12, 0.13, 0.13, 0.13, 0.13]
PESOS_TEORICO_PT = [0.25, 0.25, 0.25, 0.25]

cursos = [
    {
        "codigo": "C30S-83199",
        "curso": "Mecánica de Fluidos",
        "seccion": "2 - Teórico",
        "asistencia": 94.0,
        "tipo": "teorico",
        "objetivo": 17
    },
    {
        "codigo": "C30S-83199",
        "curso": "Mecánica de Fluidos",
        "seccion": "21 - Práctico",
        "asistencia": 94.0,
        "tipo": "practico",
        "objetivo": 18
    },
    {
        "codigo": "C30S-83200",
        "curso": "Sistemas de Manufactura Industrial",
        "seccion": "22 - Práctico",
        "asistencia": 88.0,
        "tipo": "practico",
        "objetivo": 19
    },
    {
        "codigo": "C30S-83200",
        "curso": "Sistemas de Manufactura Industrial",
        "seccion": "2 - Teórico",
        "asistencia": 88.0,
        "tipo": "teorico",
        "objetivo": 17
    },
    {
        "codigo": "C30S-83201",
        "curso": "Electrónica de Equipos Industriales",
        "seccion": "2 - Teórico",
        "asistencia": 91.0,
        "tipo": "teorico",
        "objetivo": 16
    },
    {
        "codigo": "C30S-83201",
        "curso": "Electrónica de Equipos Industriales",
        "seccion": "22 - Práctico",
        "asistencia": 91.0,
        "tipo": "practico",
        "objetivo": 18
    }
]

# =========================
# FUNCIONES DE NOTAS
# =========================

def notas_teorico(objetivo):
    pp1 = objetivo
    pt = [
        min(objetivo + 1, 20),
        max(objetivo - 1, 0),
        objetivo,
        objetivo
    ]

    pt_prom = sum(pt[i] * PESOS_TEORICO_PT[i] for i in range(4))
    nota_final = pp1 * 0.20 + pt_prom * 0.80

    return {
        "pp1": pp1,
        "pt": pt,
        "pt_prom": pt_prom,
        "nota_final": nota_final
    }


def notas_practico(objetivo):
    pp = [
        min(objetivo + 1, 20),
        max(objetivo - 1, 0),
        objetivo,
        objetivo,
        min(objetivo + 1, 20),
        max(objetivo - 1, 0),
        objetivo,
        objetivo
    ]

    pp_prom = sum(pp[i] * PESOS_PRACTICO[i] for i in range(8))

    return {
        "pp": pp,
        "pp_prom": pp_prom,
        "nota_final": pp_prom
    }


def estado(nota):
    return "A - APROBADO" if nota >= 13 else "R - REPROBADO"


# =========================
# ESTILOS
# =========================

st.markdown(
    """
    <style>
    .stApp {
        background: #f7f8fb;
        font-family: 'Segoe UI', sans-serif;
    }

    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e5e7eb;
    }

    .logo-box {
        background: #003b5c;
        color: white;
        padding: 25px 18px;
        font-size: 30px;
        font-weight: 700;
        letter-spacing: -1px;
    }

    .profile-card {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 18px;
        text-align: center;
        margin-top: 30px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    }

    .profile-icon {
        width: 70px;
        height: 70px;
        border-radius: 50%;
        background: #e5e7eb;
        margin: auto;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 35px;
        color: #777;
    }

    .main-title {
        font-size: 30px;
        font-weight: 700;
        color: #111827;
        margin-bottom: 28px;
    }

    .demo-alert {
        background: #fff7ed;
        border: 1px solid #fdba74;
        color: #9a3412;
        padding: 12px 18px;
        border-radius: 8px;
        font-weight: 600;
        margin-bottom: 18px;
    }

    .period-card {
        background: #ffffff;
        border-radius: 9px;
        box-shadow: 0 8px 18px rgba(0,0,0,0.06);
        margin-bottom: 22px;
        border: 1px solid #eef0f3;
        overflow: hidden;
    }

    .period-title {
        padding: 22px 28px;
        font-size: 18px;
        font-weight: 700;
        color: #111827;
        border-bottom: 1px solid #f0f0f0;
    }

    .table-header {
        display: grid;
        grid-template-columns: 1.2fr 2.8fr 1fr 1fr 1fr 1.2fr 0.3fr;
        padding: 16px 28px;
        color: #6b7280;
        font-size: 13px;
        background: #ffffff;
    }

    .course-row {
        display: grid;
        grid-template-columns: 1.2fr 2.8fr 1fr 1fr 1fr 1.2fr 0.3fr;
        padding: 18px 28px;
        align-items: center;
        font-size: 14px;
        border-top: 1px solid #f1f1f1;
        background: #ffffff;
    }

    .course-row:nth-child(even) {
        background: #f7f7f7;
    }

    .estado-aprobado {
        color: #111827;
        font-weight: 600;
    }

    .detalle {
        display: grid;
        grid-template-columns: 1fr 1fr 1fr;
        gap: 40px;
        background: #ffffff;
        padding: 20px 28px 26px 28px;
        border-top: 1px solid #f1f1f1;
    }

    .detalle-col {
        border-right: 1px solid #eeeeee;
        min-height: 140px;
    }

    .detalle-col:last-child {
        border-right: none;
    }

    .nota-linea {
        display: grid;
        grid-template-columns: 1.2fr 0.8fr;
        margin-bottom: 15px;
        color: #6b7280;
        font-size: 14px;
    }

    .nota-num {
        color: #000000;
        font-weight: 600;
    }

    .plus {
        color: #005c8f;
        font-weight: 700;
        font-size: 20px;
    }

    .watermark {
        position: fixed;
        right: 30px;
        bottom: 18px;
        color: rgba(180, 0, 0, 0.25);
        font-size: 22px;
        font-weight: 800;
        z-index: 9999;
        pointer-events: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# SIDEBAR
# =========================

with st.sidebar:
    st.markdown('<div class="logo-box">DemoSys</div>', unsafe_allow_html=True)
    st.write("")
    st.markdown("**Inscripción de Cursos**")
    st.markdown("**Encuestas**")
    st.markdown("**Consultas**")
    st.markdown("**Perfil**")

    st.markdown(
        """
        <div class="profile-card">
            <div class="profile-icon">👤</div>
            <p><b>Estudiante Demo</b></p>
            <p style="font-size:12px;color:#6b7280;">
                MANTENIMIENTO Y GESTIÓN DE<br>
                PLANTAS INDUSTRIALES<br>
                SEMIPRESENCIAL
            </p>
            <p style="font-size:12px;color:#16a34a;font-weight:700;">● VIGENTE</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================
# CONTENIDO PRINCIPAL
# =========================

st.markdown('<div class="main-title">Concentración de calificaciones</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="demo-alert">
        SIMULACIÓN ACADÉMICA / NO OFICIAL. Esta página es solo para practicar cálculos y visualizar promedios.
    </div>
    """,
    unsafe_allow_html=True
)

html = """
<div class="period-card">
    <div class="period-title">› Año 2026 - Periodo 1</div>

    <div class="table-header">
        <div>Código del Curso</div>
        <div>Nombre del Curso</div>
        <div>Sección</div>
        <div>Asistencia</div>
        <div>Nota Final</div>
        <div>Estado</div>
        <div></div>
    </div>
"""

for i, curso in enumerate(cursos):
    if curso["tipo"] == "teorico":
        datos = notas_teorico(curso["objetivo"])
    else:
        datos = notas_practico(curso["objetivo"])

    nota_final = round(datos["nota_final"], 1)
    nota_mostrada = round(nota_final)

    html += f"""
    <div class="course-row">
        <div>{curso["codigo"]}</div>
        <div>{curso["curso"]}</div>
        <div>{curso["seccion"]}</div>
        <div>{curso["asistencia"]:.1f}</div>
        <div>{nota_mostrada:.1f}</div>
        <div class="estado-aprobado">{estado(nota_mostrada)}</div>
        <div class="plus">⊕</div>
    </div>
    """

    if i in [0, 1]:
        if curso["tipo"] == "teorico":
            pt1, pt2, pt3, pt4 = datos["pt"]
            html += f"""
            <div class="detalle">
                <div class="detalle-col">
                    <div class="nota-linea"><span>PP 1 100%</span><span class="nota-num">{datos["pp1"]:.1f}</span></div>
                    <div class="nota-linea"><span>PP PROM 20%</span><span class="nota-num">{datos["pp1"]:.1f}</span></div>
                    <div class="nota-linea"><span>PT 1 25%</span><span class="nota-num">{pt1:.1f}</span></div>
                    <div class="nota-linea"><span>PT 2 25%</span><span class="nota-num">{pt2:.1f}</span></div>
                    <div class="nota-linea"><span>PT 3 25%</span><span class="nota-num">{pt3:.1f}</span></div>
                </div>

                <div class="detalle-col">
                    <div class="nota-linea"><span>PT 4 25%</span><span class="nota-num">{pt4:.1f}</span></div>
                    <div class="nota-linea"><span>PT PROM 80%</span><span class="nota-num">{datos["pt_prom"]:.1f}</span></div>
                    <div class="nota-linea"><span>N Pr 100%</span><span class="nota-num">{nota_final:.1f}</span></div>
                    <div class="nota-linea"><span>N Ex 0%</span><span class="nota-num">0.0</span></div>
                    <div class="nota-linea"><span>N Pr R 0%</span><span class="nota-num">0.0</span></div>
                </div>

                <div class="detalle-col">
                    <div class="nota-linea"><span>N Ex R 100%</span><span class="nota-num"></span></div>
                    <div class="nota-linea"><span>NF T 100%</span><span class="nota-num">{nota_mostrada:.1f}</span></div>
                    <div class="nota-linea"><span>NF P 0%</span><span class="nota-num"></span></div>
                    <div class="nota-linea"><span>Concepto</span><span class="nota-num"></span></div>
                    <div class="nota-linea"><span>Oportunidad</span><span class="nota-num">1</span></div>
                </div>
            </div>
            """
        else:
            pp = datos["pp"]
            html += f"""
            <div class="detalle">
                <div class="detalle-col">
                    <div class="nota-linea"><span>PP 1 12%</span><span class="nota-num">{pp[0]:.1f}</span></div>
                    <div class="nota-linea"><span>PP 2 12%</span><span class="nota-num">{pp[1]:.1f}</span></div>
                    <div class="nota-linea"><span>PP 3 12%</span><span class="nota-num">{pp[2]:.1f}</span></div>
                    <div class="nota-linea"><span>PP 4 12%</span><span class="nota-num">{pp[3]:.1f}</span></div>
                    <div class="nota-linea"><span>PP 5 13%</span><span class="nota-num">{pp[4]:.1f}</span></div>
                </div>

                <div class="detalle-col">
                    <div class="nota-linea"><span>PP 6 13%</span><span class="nota-num">{pp[5]:.1f}</span></div>
                    <div class="nota-linea"><span>PP 7 13%</span><span class="nota-num">{pp[6]:.1f}</span></div>
                    <div class="nota-linea"><span>PP 8 13%</span><span class="nota-num">{pp[7]:.1f}</span></div>
                    <div class="nota-linea"><span>PP PROM 100%</span><span class="nota-num">{datos["pp_prom"]:.1f}</span></div>
                    <div class="nota-linea"><span>N Pr 100%</span><span class="nota-num">{nota_mostrada:.1f}</span></div>
                </div>

                <div class="detalle-col">
                    <div class="nota-linea"><span>N Ex 0%</span><span class="nota-num"></span></div>
                    <div class="nota-linea"><span>N Pr R 0%</span><span class="nota-num">0.0</span></div>
                    <div class="nota-linea"><span>N Ex R 0%</span><span class="nota-num"></span></div>
                    <div class="nota-linea"><span>Concepto</span><span class="nota-num"></span></div>
                    <div class="nota-linea"><span>Oportunidad</span><span class="nota-num">1</span></div>
                </div>
            </div>
            """

html += "</div>"

html += """
<div class="period-card">
    <div class="period-title">› Año 2025 - Periodo 2</div>
</div>

<div class="period-card">
    <div class="period-title">› Año 2025 - Periodo 1</div>
</div>

<div class="watermark">DEMO / NO OFICIAL</div>
"""

st.markdown(html, unsafe_allow_html=True)

# =========================
# RESUMEN DE CÁLCULO
# =========================

st.write("")
st.subheader("Resumen calculado")

resumen = []

for curso in cursos:
    if curso["tipo"] == "teorico":
        datos = notas_teorico(curso["objetivo"])
    else:
        datos = notas_practico(curso["objetivo"])

    nota = round(datos["nota_final"])
    resumen.append(
        {
            "Código": curso["codigo"],
            "Curso": curso["curso"],
            "Sección": curso["seccion"],
            "Promedio calculado": round(datos["nota_final"], 2),
            "Nota mostrada": nota,
            "Estado": estado(nota)
        }
    )

st.dataframe(resumen, use_container_width=True)
