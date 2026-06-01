import streamlit as st
import datetime

st.set_page_config(page_title="Gestão Escolar", page_icon="🏫", layout="wide")
st.title("🏫 Sistema de Gestão Escolar Inteligente")

if "faltas_prof" not in st.session_state: st.session_state.faltas_prof = []
if "faltas_alunos" not in st.session_state: st.session_state.faltas_alunos = []
if "notas" not in st.session_state: st.session_state.notas = {}

professores = ["Professora Ana", "Professor Pedro", "Professora Sofia"]
turmas = ["10º A", "11º B"]
disciplinas = {"10º A": ["Matemática", "Física"], "11º B": ["Química", "Português"]}
alunos = {"10º A": ["João Silva", "Maria Santos", "Pedro Costa"], "11º B": ["Ana Rodrigues", "Lucas Martins", "Beatriz Lima"]}

menu = st.sidebar.radio("Selecione o Painel:", ["🏢 Painel do Diretor", "👨‍🏫 Painel do Professor", "📜 Boletins e Estatísticas"])

if menu == "🏢 Painel do Diretor":
    st.header("🏢 Controlo Administrativo (Diretor)")
    tab1, tab2 = st.tabs(["🔴 Registar Falta de Docente", "📊 Relatório Salarial"])
    with tab1:
        prof_sel = st.selectbox("Selecione o Professor:", professores)
        tipo_falta = st.radio("Tipologia da Falta:", ["Justificada", "Injustificada (Desconto)", "Licença Médica"])
        if st.button("Gravar Falta no Registro Diário"):
            st.session_state.faltas_prof.append({"Professor": prof_sel, "Data": str(datetime.date.today()), "Tipo": tipo_falta})
            st.success(f"Falta registada com sucesso para {prof_sel}!")
    with tab2:
        if st.session_state.faltas_prof: st.table(st.session_state.faltas_prof)
        else: st.info("Nenhuma falta de professor registada até ao momento. Frequência a 100%!")

elif menu == "👨‍🏫 Painel do Professor":
    st.header("👨‍🏫 Controlo Pedagógico (Professores)")
    turma_sel = st.selectbox("Selecione a Turma:", turmas)
    disc_sel = st.selectbox("Selecione a Disciplina:", disciplinas[turma_sel])
    tab1, tab2 = st.tabs(["📱 Chamada Digital", "📝 Lançar Notas"])
    with tab1:
        st.write("Marque a caixa apenas se o aluno **FALTOU**:")
        for aluno in alunos[turma_sel]:
            falta = st.checkbox(f"❌ Falta para: {aluno}", key=f"f_{aluno}")
            if falta and {"Aluno": aluno, "Turma": turma_sel, "Disciplina": disc_sel} not in st.session_state.faltas_alunos:
                st.session_state.faltas_alunos.append({"Aluno": aluno, "Turma": turma_sel, "Disciplina": disc_sel, "Data": str(datetime.date.today())})
        if st.button("Guardar Diário de Classe"): st.success("Chamada processada com sucesso!")
    with tab2:
        tipo_prova = st.selectbox("Tipo de Avaliação:", ["Prova Escolar (PE)", "Prova Trimestral (PT)"])
        for aluno in alunos[turma_sel]:
            chave = f"{aluno}_{disc_sel}_{tipo_prova}"
            nota = st.number_input(f"Nota de {aluno} (0-20):", min_value=0.0, max_value=20.0, step=0.5, key=chave)
            st.session_state.notas[chave] = nota
        if st.button("Publicar Pauta de Notas"): st.success("Notas guardadas na base de dados!")

elif menu == "📜 Boletins e Estatísticas":
    st.header("📜 Relatórios Oficiais do Sistema")
    opcao_rel = st.selectbox("O que deseja emitir?", ["Boletim Individual do Aluno", "Estatística Geral da Sala"])
    if opcao_rel == "Boletim Individual do Aluno":
        all_alunos = alunos["10º A"] + alunos["11º B"]
        aluno_sel = st.selectbox("Escolha o Aluno:", all_alunos)
        st.subheader(f"📄 Boletim de Notas: {aluno_sel}")
        t_aluno = "10º A" if aluno_sel in alunos["10º A"] else "11º B"
        for d in disciplinas[t_aluno]:
            pe = st.session_state.notas.get(f"{aluno_sel}_{d}_Prova Escolar (PE)", 0.0)
            pt = st.session_state.notas.get(f"{aluno_sel}_{d}_Prova Trimestral (PT)", 0.0)
            media = (pe + pt) / 2
            estado = "🟢 Aprovado" if media >= 10 else "🔴 Reprovado / Recurso"
            st.write(f"📖 **{d}** | PE: {pe} | PT: {pt} | **Média: {media}** -> {estado}")
        total_f = len([f for f in st.session_state.faltas_alunos if f["Aluno"] == aluno_sel])
        st.warning(f"⚠️ Total de faltas acumuladas: {total_f}")
    elif opcao_rel == "Estatística Geral da Sala":
        t_est = st.selectbox("Selecione a Sala para Análise:", turmas)
        st.subheader(f"📊 Relatório Estatístico - Turma {t_est}")
        faltas_sala = len([f for f in st.session_state.faltas_alunos if f["Turma"] == t_est])
        st.metric(label="Total de Faltas Registadas na Sala", value=faltas_sala)
