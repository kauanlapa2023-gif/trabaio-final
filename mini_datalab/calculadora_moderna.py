"""Calculadora Moderna - media e acompanhamento escolar."""

from __future__ import annotations

import streamlit as st


st.set_page_config(
    page_title="Calculadora Moderna",
    page_icon="",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap');

    :html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #f7f8fc; }
    [data-testid="stHeader"] { background: transparent; }

    .topbar {
        display: flex;
        align-items: center;
        gap: 14px;
        margin: 12px 0 28px;
    }
    .brand-mark {
        width: 46px;
        height: 46px;
        border-radius: 14px;
        background: #5b5ce2;
        display: grid;
        place-items: center;
        color: white;
        font-family: 'Manrope', sans-serif;
        font-size: 22px;
        box-shadow: 0 8px 20px rgba(91,92,226,.22);
    }
    .brand-name {
        font-family: 'Manrope', sans-serif;
        font-size: 21px;
        font-weight: 800;
        color: #20243a;
    }
    .brand-name span { color: #6f70df; }

    .hero {
        background: linear-gradient(135deg, #f1efff 0%, #eaf4ff 100%);
        border: 1px solid #e5e3fa;
        border-radius: 24px;
        padding: 28px 32px;
        margin-bottom: 24px;
    }
    .hero h1 {
        margin: 0 0 6px;
        font-family: 'Manrope', sans-serif;
        color: #24283b;
        font-size: 32px;
    }
    .hero p { margin: 0; color: #777c91; font-size: 16px; }

    .panel {
        background: white;
        border: 1px solid #ececf3;
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 8px 28px rgba(40,44,76,.04);
    }
    .panel-title {
        color: #292d43;
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
        font-size: 18px;
        margin-bottom: 18px;
    }
    .result-card {
        border-radius: 18px;
        padding: 24px;
        min-height: 168px;
    }
    .result-card.aprovado { background: #eaf9f1; border: 1px solid #cfeedd; }
    .result-card.recuperacao { background: #fff7e8; border: 1px solid #f3dfb6; }
    .result-card.reprovado { background: #fff0f0; border: 1px solid #f4caca; }
    .result-label {
        color: #7d8192;
        font-size: 13px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: .7px;
    }
    .result-value {
        font-family: 'Manrope', sans-serif;
        font-size: 42px;
        font-weight: 800;
        line-height: 1.15;
        color: #252940;
    }
    .result-status {
        display: inline-block;
        margin-top: 12px;
        font-weight: 800;
        font-size: 14px;
    }
    .aprovado .result-status { color: #258561; }
    .recuperacao .result-status { color: #b77a1c; }
    .reprovado .result-status { color: #ba5050; }
    .hint-card {
        background: #f5f6fb;
        border-radius: 16px;
        padding: 18px;
        color: #62677b;
        line-height: 1.55;
        font-size: 14px;
        min-height: 105px;
    }
    .stat-card {
        background: white;
        border: 1px solid #ececf3;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 12px;
    }
    .stat-label { color: #969aaa; font-size: 12px; font-weight: 700; }
    .stat-value {
        color: #30344a;
        font-family: 'Manrope', sans-serif;
        font-size: 24px;
        font-weight: 800;
    }
    [data-testid="stNumberInput"] input {
        border-radius: 10px;
        height: 44px;
        border: 1px solid #e3e4ed;
    }
    [data-testid="stTextInput"] input {
        border-radius: 10px;
        height: 44px;
    }
    .stButton button {
        border-radius: 10px;
        height: 44px;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "grades" not in st.session_state:
    st.session_state.grades = [8.5, 7.0, 9.2, 6.8]

st.markdown(
    """
    <div class="topbar">
      <div class="brand-mark">C</div>
      <div class="brand-name">Calculadora <span>Moderna</span></div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
      <h1>Organize suas notas</h1>
      <p>Adicione suas notas, calcule a media e descubra onde melhorar.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1.55, 1], gap="large")

with left:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Suas notas</div>', unsafe_allow_html=True)

    student_name = st.text_input(
        "Nome do aluno",
        placeholder="Digite seu nome",
    )

    for index in range(len(st.session_state.grades)):
        c1, c2 = st.columns([5, 1])
        with c1:
            st.session_state.grades[index] = st.number_input(
                f"Nota {index + 1}",
                min_value=0.0,
                max_value=10.0,
                value=float(st.session_state.grades[index]),
                step=0.1,
                key=f"grade_{index}",
            )
        with c2:
            st.write("")
            st.write("")
            if st.button("Remover", key=f"remove_{index}", use_container_width=True):
                st.session_state.grades.pop(index)
                st.rerun()

    b1, b2 = st.columns(2)
    with b1:
        if st.button("Adicionar nota", use_container_width=True):
            st.session_state.grades.append(0.0)
            st.rerun()
    with b2:
        if st.button("Limpar notas", use_container_width=True):
            st.session_state.grades = [0.0]
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Resultado</div>', unsafe_allow_html=True)

    valid_grades = [grade for grade in st.session_state.grades if grade is not None]
    total = sum(valid_grades)
    average = total / len(valid_grades) if valid_grades else 0.0

    if average >= 7:
        status = "Aprovado"
        status_class = "aprovado"
        help_text = "Otimo trabalho! Continue mantendo o ritmo e revise os assuntos em que teve menor desempenho."
    elif average >= 5:
        status = "Recuperacao"
        status_class = "recuperacao"
        help_text = "Voce esta no caminho. Reserve um tempo extra para revisar conteudos e tente elevar as proximas notas."
    else:
        status = "Precisa melhorar"
        status_class = "reprovado"
        help_text = "Nao desanime. Organize um plano de estudos, revise os temas basicos e procure ajuda do professor."

    greeting = f" {student_name}" if student_name else ""

    st.markdown(
        f"""
        <div class="result-card {status_class}">
          <div class="result-label">Media geral{greeting}</div>
          <div class="result-value">{average:.1f}</div>
          <div class="result-status">{status}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    sc1, sc2 = st.columns(2)
    with sc1:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Somatoria</div><div class="stat-value">{total:.1f}</div></div>',
            unsafe_allow_html=True,
        )
    with sc2:
        st.markdown(
            f'<div class="stat-card"><div class="stat-label">Notas usadas</div><div class="stat-value">{len(valid_grades)}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        f'<div class="hint-card"><strong>Pedir ajuda</strong><br>{help_text}</div>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)
