import streamlit as st

st.title('Cadastro de Candidatos')

nome = st.text_input("Digite o nome do candidato")
endereco = st.text_input("Digite o endereço do candidato")
nsc= st.date_input("Data de Nascimento do candidato")
cargo = st.selectbox("Cargo", ["Desenvoldedor Front-End", "Desenvolvedor Back-End", "Desenvolvedor Full Stack"])

cadastrar = st.button("Cadastrar Candidato")

if cadastrar:
    with open("candidatos", "a", enconding="utf8") as arquivo:
        arquivo.write(f"{nome}, {endereco}, {nsc}, {cargo}\n")
        st.success("Candidato cadastrado com sucesso!")