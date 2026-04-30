import streamlit as st
import calculadora as calc

st.title("Calculadora")
st.image("https://tse4.mm.bing.net/th/id/OIP.BPeiCpPjqTD7GrHcCsNFKgHaHa?r=0&cb=thfvnext&rs=1&pid=ImgDetMain&o=7&rm=3", width=200)
numero1 = st.number_input("digite o primeiro número", step=0.1, value=None)
numero2 = st.number_input("digite o segundo número", step=0.1, value=None)
operacao = st.selectbox("Selecione a operação", ["+", "-", "*", "/"])
if st.button("calcular"):
    resultado = calc.calcular(numero1, numero2, operacao)
    st.toast(f"O resultado é: {resultado}", duration=10, icon="✅")
    if resultado == 67:
        st.image("https://i.ytimg.com/vi/Fv_TznNhwaY/oar2.jpg?sqp=-oaymwEkCJUDENAFSFqQAgHyq4qpAxMIARUAAAAAJQAAyEI9AICiQ3gB&rs=AOn4CLBZHsYY95KwmfNoYdmdofuVRzPVcg")
