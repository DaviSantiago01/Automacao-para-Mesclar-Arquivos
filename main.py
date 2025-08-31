# Importações necessárias
import PyPDF2  # Biblioteca para manipulação de arquivos PDF
import os      # Biblioteca para operações do sistema operacional
import streamlit as st  # Framework para criação de aplicações web

def mesclar_pdfs(arquivos_carregados):
    """
    Função responsável por mesclar múltiplos arquivos PDF em um único arquivo.
    
    Args:
        arquivos_carregados (list): Lista de arquivos PDF carregados pelo usuário
    """
    # Cria um objeto PdfMerger para combinar os PDFs
    merger = PyPDF2.PdfMerger()
    
    # Itera sobre cada arquivo carregado e adiciona ao merger
    for arquivo in arquivos_carregados:
        merger.append(arquivo)
    
    # Salva o arquivo final mesclado
    merger.write("arquivo_final.pdf")

# Configuração da interface Streamlit
st.title("🔗 Merge de PDFs")
st.write("Aplicação simples para mesclar múltiplos arquivos PDF em um único documento.")

# Widget para upload de múltiplos arquivos PDF
arquivos_carregados = st.file_uploader(
    "📁 Adicione os arquivos PDF", 
    type="pdf", 
    accept_multiple_files=True,
    help="Selecione um ou mais arquivos PDF para mesclar"
)

# Lógica principal da aplicação
if arquivos_carregados:
    # Mostra quantos arquivos foram carregados
    st.info(f"📄 {len(arquivos_carregados)} arquivo(s) carregado(s)")
    
    # Botão para executar a mesclagem
    if st.button("🔄 Mesclar Arquivos!"):
        mesclar_pdfs(arquivos_carregados) 
        st.success("✅ Arquivos mesclados com sucesso! O arquivo 'arquivo_final.pdf' foi criado.")
else:
    st.info("⬆️ Adicione os arquivos PDF para começar!")