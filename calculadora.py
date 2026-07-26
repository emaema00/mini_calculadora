import streamlit as st

# =========================
# CONFIGURACIÓN
# =========================

st.set_page_config(
    page_title="Calculadora de compras",
    page_icon="🛒",
    layout="centered"
)

st.markdown("""
<style>
#MainMenu {
    visibility: hidden;
}

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

[data-testid="stStatusWidget"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# =========================
# CARGAR CSS
# =========================

with open("styles.css", encoding="utf-8") as archivo_css:
    st.markdown(
        f"<style>{archivo_css.read()}</style>",
        unsafe_allow_html=True
    )

# =========================
# ESTADO DE LA APLICACIÓN
# =========================

if "total" not in st.session_state:
    st.session_state.total = 0.0

if "monto" not in st.session_state:
    st.session_state.monto = ""

# =========================
# FUNCIONES
# =========================

def agregar_numero(numero):
    if numero == "." and "." in st.session_state.monto:
        return

    if numero == "." and st.session_state.monto == "":
        st.session_state.monto = "0."
        return

    st.session_state.monto += numero


def borrar_ultimo():
    st.session_state.monto = st.session_state.monto[:-1]


def agregar_al_total():
    if not st.session_state.monto:
        return

    try:
        valor = float(st.session_state.monto)
        st.session_state.total += valor
        st.session_state.monto = ""
    except ValueError:
        pass


def quitar_del_total():
    if not st.session_state.monto:
        return

    try:
        valor = float(st.session_state.monto)
        st.session_state.total -= valor
        st.session_state.monto = ""
    except ValueError:
        pass


def reiniciar():
    st.session_state.total = 0.0
    st.session_state.monto = ""


# =========================
# PANTALLA
# =========================

monto_mostrado = st.session_state.monto if st.session_state.monto else "0"

st.markdown(
    f"""
    <div class="total">
        Total actual: ${st.session_state.total:.2f}
    </div>

    <div class="monto-ingresado">
        $ {monto_mostrado}
    </div>
    """,
    unsafe_allow_html=True
)

# =========================
# TECLADO NUMÉRICO
# =========================

fila1 = st.columns(3, gap="small")

fila1[0].button("7", key="numero_7", on_click=agregar_numero, args=("7",), use_container_width=True)
fila1[1].button("8", key="numero_8", on_click=agregar_numero, args=("8",), use_container_width=True)
fila1[2].button("9", key="numero_9", on_click=agregar_numero, args=("9",), use_container_width=True)

fila2 = st.columns(3, gap="small")

fila2[0].button("4", key="numero_4", on_click=agregar_numero, args=("4",), use_container_width=True)
fila2[1].button("5", key="numero_5", on_click=agregar_numero, args=("5",), use_container_width=True)
fila2[2].button("6", key="numero_6", on_click=agregar_numero, args=("6",), use_container_width=True)

fila3 = st.columns(3, gap="small")

fila3[0].button("1", key="numero_1", on_click=agregar_numero, args=("1",), use_container_width=True)
fila3[1].button("2", key="numero_2", on_click=agregar_numero, args=("2",), use_container_width=True)
fila3[2].button("3", key="numero_3", on_click=agregar_numero, args=("3",), use_container_width=True)

fila4 = st.columns(3, gap="small")

fila4[0].button("0", key="numero_0", on_click=agregar_numero, args=("0",), use_container_width=True)
fila4[1].button(".", key="numero_punto", on_click=agregar_numero, args=(".",), use_container_width=True)
fila4[2].button("⌫", key="borrar", on_click=borrar_ultimo, use_container_width=True)

# =========================
# OPERACIONES
# =========================

col1, col2 = st.columns(2, gap="small")

with col1:
    st.button(
        "＋ AGREGAR",
        key="agregar",
        on_click=agregar_al_total,
        use_container_width=True
    )

with col2:
    st.button(
        "− QUITAR",
        key="quitar",
        on_click=quitar_del_total,
        use_container_width=True
    )

st.button(
    "REINICIAR TOTAL",
    key="reiniciar",
    on_click=reiniciar,
    use_container_width=True
)