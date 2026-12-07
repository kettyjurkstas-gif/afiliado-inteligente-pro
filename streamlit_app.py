import streamlit as st
from google import genai

st.set_page_config(
    page_title="Afiliado Inteligente PRO",
    page_icon="🚀"
)
import hmac

senha = st.text_input("Digite sua senha de acesso", type="password")

if not hmac.compare_digest(senha, st.secrets["APP_PASSWORD"]):
    st.info("Digite a senha correta para acessar.")
    st.stop()

st.title("🚀 Afiliado Inteligente PRO")
st.subheader("Seu assistente de marketing digital")

produto = st.text_input("Nome do produto")
preco = st.text_input("Preço R$")
comissao = st.number_input(
    "Comissão %", min_value=0, max_value=100
)
beneficio = st.text_area("Benefícios do produto")
link = st.text_input("Link de afiliado")

if st.button("Gerar campanha"):
    if not produto or not link:
        st.warning("Preencha o produto e o link.")
    else:
        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            prompt = f"""
            Crie uma campanha de marketing para:
            Produto: {produto}
            Preço: R$ {preco}
            Comissão: {comissao}%
            Benefícios: {beneficio}
            Link: {link}

            Crie:
            1. Anúncio para WhatsApp
            2. Legenda para Instagram
            3. Roteiro para TikTok
            4. Hashtags
            5. Frase de venda

            Informe que é publicidade de afiliado.
            Não invente benefícios ou descontos.
            """

            with st.spinner("Criando sua campanha..."):
                resposta = client.models.generate_content(
                    model="gemini-flash-latest",
                    contents=prompt
                )

            st.success("Campanha criada!")
            st.markdown(resposta.text)

           
        except Exception as e:
            st.error(f"Tipo do erro: {type(e).__name__}")
            st.error(f"Código do erro: {getattr(e, 'code', 'Indisponível')}")
        
