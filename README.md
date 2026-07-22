# 📝 Transcrevendo uma Imagem em Texto com AWS Textract

![AWS](https://img.shields.io/badge/AWS-Cloud_Computing-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Amazon Textract](https://img.shields.io/badge/Amazon_Textract-OCR-232F3E?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-2EA44F?style=for-the-badge)

## 📌 Sobre o projeto

Este repositório apresenta a resolução do desafio **“Transcrevendo uma Imagem em Texto com AWS Textract”**, desenvolvido durante a formação **Nexa — Análise Avançada de Imagens e Texto com IA na AWS**, da Digital Innovation One (DIO).

O objetivo é demonstrar como o **Amazon Textract** pode reconhecer textos em imagens e convertê-los em informações legíveis por máquina. O projeto apresenta duas formas de utilização:

1. **Console AWS:** demonstração visual do envio e da análise de um documento.
2. **Python com Boto3:** automação da extração de texto por meio da API `DetectDocumentText`.

> 🔗 [Repositório-base do desafio](https://github.com/digitalinnovationone/nexa-analise-avancada-de-imagens-e-texto-com-ia-na-aws)

## 🎯 Objetivos

- Conhecer os recursos de OCR do Amazon Textract.
- Extrair linhas de texto de uma imagem pelo Console AWS.
- Automatizar a mesma operação com Python e Boto3.
- Compreender a estrutura da resposta retornada pelo serviço.
- Identificar aplicações profissionais para processamento inteligente de documentos.

## ☁️ O que é o Amazon Textract?

O **Amazon Textract** é um serviço de Machine Learning da AWS capaz de detectar textos impressos e manuscritos em documentos digitalizados. Além do OCR tradicional, o serviço oferece recursos para identificar elementos estruturados, como formulários, tabelas, pares chave–valor e layout.

Neste projeto, o script Python utiliza a operação `detect_document_text`, que retorna blocos de informações. As linhas reconhecidas são identificadas pelos blocos com `BlockType` igual a `LINE`.

## 🗂️ Estrutura do repositório

```text
aws-textract-transcricao/
├── assets/
│   └── screenshots/
│       └── README.md
├── samples/
│   └── README.md
├── src/
│   └── main.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## 🛠️ Tecnologias utilizadas

- Amazon Web Services (AWS)
- Amazon Textract
- Python 3.10 ou superior
- Boto3 — SDK da AWS para Python
- AWS CLI para configuração local das credenciais
- Git e GitHub

## ✅ Pré-requisitos

- Conta AWS ativa.
- Usuário ou perfil IAM autorizado a executar `textract:DetectDocumentText`.
- Python 3.10 ou superior instalado.
- AWS CLI configurada, caso utilize a automação em Python.
- Imagem em formato JPEG ou PNG para o teste.

> [!IMPORTANT]
> O Amazon Textract é um serviço cobrado conforme o uso. Consulte a [página oficial de preços](https://aws.amazon.com/textract/pricing/) antes de executar testes em grande volume.

> [!WARNING]
> Não publique chaves de acesso, arquivos de credenciais ou documentos que contenham dados pessoais e sigilosos. Utilize perfis IAM e o princípio do menor privilégio.

## 🚀 Parte 1 — Utilização pelo Console AWS

### 1. Acessar o Console da AWS

Acesse o [Console de Gerenciamento da AWS](https://console.aws.amazon.com/) e autentique-se com uma conta autorizada.

> 📸 **Screenshot 01:** tela inicial do Console AWS.

<!-- Depois de adicionar o arquivo, remova este comentário:
![Tela inicial do Console AWS](assets/screenshots/01-console-aws.png)
-->

### 2. Localizar o Amazon Textract

Utilize a barra de pesquisa do console, procure por **Textract** e selecione o serviço **Amazon Textract**.

> 📸 **Screenshot 02:** busca pelo Amazon Textract.

<!--
![Busca pelo Amazon Textract](assets/screenshots/02-busca-textract.png)
-->

### 3. Abrir a demonstração de análise

Na página do serviço, acesse a demonstração de análise de documentos para testar o reconhecimento sem escrever código.

> 📸 **Screenshot 03:** página de demonstração do serviço.

<!--
![Demonstração de análise](assets/screenshots/03-demonstracao.png)
-->

### 4. Enviar a imagem

Selecione a opção para carregar um documento e escolha uma imagem legível. Imagens com boa resolução, contraste e alinhamento tendem a produzir resultados melhores.

> 📸 **Screenshot 04:** upload da imagem utilizada no desafio.

<!--
![Upload da imagem](assets/screenshots/04-upload.png)
-->

### 5. Analisar o resultado

Após o processamento, compare o documento original com os textos e elementos identificados pelo Textract. Observe as linhas reconhecidas, a localização dos elementos e os níveis de confiança apresentados.

> 📸 **Screenshot 05:** texto reconhecido pelo Amazon Textract.

<!--
![Resultado da análise](assets/screenshots/05-resultado.png)
-->

## 🐍 Parte 2 — Automação com Python e Boto3

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/aws-textract-transcricao.git
cd aws-textract-transcricao
```

### 2. Criar e ativar um ambiente virtual

No Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar as credenciais da AWS

Utilize a AWS CLI para criar um perfil local:

```bash
aws configure
```

Informe a chave de acesso, a chave secreta, a região padrão e o formato de saída. O Boto3 localizará automaticamente o perfil configurado.

> Não adicione o diretório `.aws`, arquivos `.env` ou credenciais ao repositório.

### 5. Adicionar uma imagem de teste

Coloque uma imagem JPEG ou PNG dentro da pasta `samples/`. Utilize apenas documentos fictícios ou devidamente anonimizados.

### 6. Executar a transcrição

```bash
python src/main.py --image samples/documento.png
```

Para escolher outra região:

```bash
python src/main.py --image samples/documento.png --region us-east-1
```

Para salvar o texto em um arquivo:

```bash
python src/main.py --image samples/documento.png --output resultado.txt
```

### Exemplo de saída

```text
Texto extraído da imagem:
----------------------------------------
Exemplo de conteúdo reconhecido
Segunda linha do documento
```

## ⚙️ Como o código funciona

```mermaid
flowchart TD
    A[Imagem local] --> B[Leitura em bytes]
    B --> C[Amazon Textract]
    C --> D[Blocos da resposta]
    D --> E[Filtragem por LINE]
    E --> F[Terminal ou arquivo TXT]
```

O script executa as seguintes etapas:

1. Valida o caminho e a extensão da imagem.
2. Inicializa o cliente do Amazon Textract na região informada.
3. Lê o documento em formato binário.
4. Envia os bytes para `detect_document_text`.
5. Seleciona os blocos classificados como linhas.
6. Exibe o conteúdo no terminal e, opcionalmente, salva o resultado em `.txt`.

## 💡 Insights

- O Textract transforma documentos visuais em dados que podem ser pesquisados e processados.
- A resposta da API contém blocos com tipos, textos, coordenadas e níveis de confiança.
- A qualidade da imagem influencia diretamente a precisão do OCR.
- A demonstração no console é útil para validar rapidamente um documento antes da integração.
- A automação com Boto3 permite processar documentos dentro de pipelines e aplicações.
- Resultados com baixa confiança devem ser encaminhados para validação humana.
- Em produção, é necessário implementar segurança, rastreabilidade, monitoramento e controle de custos.

## 🌎 Possibilidades

| Área | Aplicação prática |
| --- | --- |
| Financeiro | Extração de dados de notas fiscais, faturas e recibos. |
| Bancos e seguros | Processamento de propostas, formulários e documentos de sinistros. |
| Saúde | Digitalização de formulários e documentos administrativos. |
| Jurídico | Indexação e pesquisa em contratos e processos digitalizados. |
| Recursos Humanos | Leitura de formulários cadastrais e currículos. |
| Logística | Processamento de pedidos, romaneios e comprovantes de entrega. |
| Varejo | Leitura de cupons, pedidos de compra e fichas de produtos. |
| Setor público | Digitalização e classificação de arquivos administrativos. |

## 🔄 Melhorias futuras

- Receber documentos armazenados no Amazon S3.
- Processar arquivos automaticamente com AWS Lambda.
- Criar operações assíncronas para documentos com várias páginas.
- Armazenar os resultados no Amazon DynamoDB ou Amazon RDS.
- Implementar testes automatizados com mocks do serviço.
- Criar um fluxo de revisão para detecções com baixa confiança.
- Exportar resultados estruturados em JSON ou CSV.

## 📚 Referências

- [Amazon Textract — documentação oficial](https://docs.aws.amazon.com/textract/latest/dg/what-is.html)
- [DetectDocumentText — API Reference](https://docs.aws.amazon.com/textract/latest/dg/API_DetectDocumentText.html)
- [Boto3 — documentação do Textract](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/textract.html)
- [Preços do Amazon Textract](https://aws.amazon.com/textract/pricing/)
- [Repositório-base da formação](https://github.com/digitalinnovationone/nexa-analise-avancada-de-imagens-e-texto-com-ia-na-aws)

## 📄 Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais informações.

---

⭐ Se este projeto foi útil, considere deixar uma estrela no repositório.
