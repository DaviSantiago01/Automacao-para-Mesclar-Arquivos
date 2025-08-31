# 🔗 PDF Merger - Sistema de Mesclagem de PDFs

Uma aplicação web simples e intuitiva para mesclar múltiplos arquivos PDF em um único documento, desenvolvida com Streamlit e PyPDF2.

## 📋 Descrição

Este sistema permite que você:
- Carregue múltiplos arquivos PDF simultaneamente
- Mescle todos os arquivos em um único PDF
- Baixe o arquivo final mesclado
- Interface web amigável e responsiva

## 🚀 Funcionalidades

- ✅ Upload de múltiplos arquivos PDF
- ✅ Mesclagem automática dos arquivos
- ✅ Interface web intuitiva
- ✅ Feedback visual do processo
- ✅ Contador de arquivos carregados

## 🛠️ Tecnologias Utilizadas

- **Python 3.x** - Linguagem de programação
- **Streamlit** - Framework para criação da interface web
- **PyPDF2** - Biblioteca para manipulação de arquivos PDF

## 📦 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes do Python)

### Passos para instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/pdf-merger.git
   cd pdf-merger
   ```

2. **Crie um ambiente virtual (recomendado):**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual:**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

4. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Como Usar

1. **Execute a aplicação:**
   ```bash
   streamlit run main.py
   ```

2. **Acesse a aplicação:**
   - Abra seu navegador e vá para `http://localhost:8501`

3. **Use a aplicação:**
   - Clique em "Browse files" para selecionar os arquivos PDF
   - Selecione múltiplos arquivos PDF que deseja mesclar
   - Clique no botão "🔄 Mesclar Arquivos!"
   - O arquivo mesclado será salvo como `arquivo_final.pdf`

## 📁 Estrutura do Projeto

```
pdf-merger/
│
├── main.py              # Arquivo principal da aplicação
├── requirements.txt     # Dependências do projeto
├── README.md           # Documentação do projeto
├── .gitignore          # Arquivos ignorados pelo Git
└── venv/               # Ambiente virtual (não versionado)
```

## 🔧 Dependências

- `PyPDF2==3.0.1` - Manipulação de arquivos PDF
- `streamlit==1.28.1` - Framework web para Python

## 📝 Exemplo de Uso

1. Inicie a aplicação com `streamlit run main.py`
2. Carregue os arquivos PDF que deseja mesclar
3. Clique em "Mesclar Arquivos!"
4. O arquivo `arquivo_final.pdf` será criado no diretório do projeto

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

Desenvolvido com ❤️ por [Seu Nome]

## 📞 Suporte

Se você encontrar algum problema ou tiver sugestões, por favor:
- Abra uma [issue](https://github.com/seu-usuario/pdf-merger/issues)
- Entre em contato através do email: seu-email@exemplo.com

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!