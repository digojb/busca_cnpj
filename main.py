import requests
import streamlit as st
import re

def format_cnpj(cnpj):
    return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:14]}"

def format_cep(cep):
    return f"{cep[:5]}-{cep[5:8]}"

st.set_page_config(page_title="Busca CNPJ", layout="centered")
st.title("Consulta CNPJ")

st.markdown("Digite um CNPJ para buscar informações da empresa correspondente.")

cnpj_input = st.text_input("CNPJ:", help="Aceita o cnpj com ou sem pontuação.")


if st.button("Buscar"):
    if cnpj_input:
        cnpj_clean = re.sub(r'\D', '', cnpj_input)

        if len(cnpj_clean) != 14:
            st.error("CNPJ inválido. Certifique-se de que o CNPJ possui 14 dígitos.")
        else:
            api_url = f'https://brasilapi.com.br/api/cnpj/v1/{cnpj_clean}'
            response = requests.get(api_url)

            if response.status_code == 200:
                data = response.json()
                st.success("CNPJ encontrado com sucesso!")

                st.subheader("Informações da Empresa")

                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Razão Social:**")
                    st.write(f"{data.get('razao_social', 'N/A')}")
                    st.write(f"**Nome Fantasia:**")
                    st.write(f"{data.get('nome_fantasia', 'N/A')}")
                    st.write(f"**CNPJ:**")
                    st.write(format_cnpj(data.get('cnpj', 'N/A')))
                    st.write(f"**Atividade Principal:**")
                    st.write(f"{data.get('atividade_principal', [{'text': 'N/A'}])[0]['text']}")
                    st.write(f"**Endereço:**")
                    st.write(f"{data.get('descricao_tipo_logradouro', 'N/A')}, {data.get('logradouro', 'N/A')}, {data.get('numero', 'N/A')}")
                    st.write(f"{data.get('bairro', 'N/A')} - {data.get('municipio', 'N/A')}/{data.get('uf', 'N/A')}")
                    st.write(f"**CEP:**")
                    st.write(format_cep(data.get('cep', 'N/A')))
                with col2:
                    st.write(f"**Data de Abertura:**")
                    st.write(f"{data.get('data_abertura', 'N/A')}")
                    st.write(f"**Natureza Jurídica:**")
                    st.write(f"{data.get('natureza_juridica', 'N/A')}")
                    st.write(f"**Situação Cadastral:**")
                    st.write(f"{data.get('situacao_cadastral', 'N/A')}")
                    st.write(f"**Telefone:**")
                    st.write(f"{data.get('telefone', 'N/A')}")
                    st.write(f"**E-mail:**")
                    st.write(f"{data.get('email', 'N/A')}")

                st.subheader("Socios")
                socios = data.get('qsa', [])

                if socios:
                    for socio in socios:
                        st.write(f"Nome: {socio.get('nome_socio', 'N/A')}, Qualificação: {socio.get('qualificacao_socio', 'N/A')}")
            else:
                st.error("CNPJ não encontrado.")

else:
    st.error("Por favor, insira um CNPJ para buscar.")