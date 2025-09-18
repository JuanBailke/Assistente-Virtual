# Assistente Virtual em Python

## 📖 Sobre o Projeto

Este projeto consiste na criação de um assistente virtual do zero utilizando Python e bibliotecas de Processamento de Linguagem Natural (PLN). O assistente é capaz de ouvir comandos de voz, processá-los e executar tarefas automatizadas, como realizar pesquisas online e abrir aplicações web.

Este é o projeto final desenvolvido como parte do curso **BairesDev - Machine Learning Training** da plataforma **DIO (Digital Innovation One)**.

- **Link do Curso:** [BairesDev - Machine Learning Training](https://web.dio.me/track/bairesdev-machine-learning-training)

---

## ✨ Funcionalidades

O assistente virtual atualmente suporta os seguintes comandos de voz:

* **🎙️ Reconhecimento de Fala:** Converte a fala do usuário (em português) para texto.
* **🗣️ Síntese de Voz:** Responde aos comandos com uma voz sintetizada.
* **🌐 Abrir YouTube:** Abre o site do YouTube no navegador padrão.
* **📚 Pesquisar na Wikipedia:** Realiza uma busca sobre um tópico específico na Wikipedia e lê o início do resumo.
* **🏥 Encontrar Farmácias:** Abre o Google Maps com uma busca por farmácias próximas à localização do usuário.

---

## 🛠️ Tecnologias e Bibliotecas

Este projeto foi construído utilizando as seguintes tecnologias:

* **Python 3.13**
* **SpeechRecognition:** Para o reconhecimento de fala (Speech-to-Text).
* **gTTS (Google Text-to-Speech):** Para a síntese de voz (Text-to-Speech).
* **Playsound:** Para reproduzir os arquivos de áudio gerados.
* **Wikipedia-API:** Para interagir com a API da Wikipedia e buscar artigos.
* **Webbrowser:** Para controlar o navegador web e abrir sites.

---

## ⚙️ Instalação e Configuração

Para executar este projeto em sua máquina local, siga os passos abaixo.

**1. Pré-requisitos:**
* Ter o [Python 3](https://www.python.org/downloads/) instalado.
* Ter o `pip` (gerenciador de pacotes do Python) instalado.
* Um microfone configurado no seu sistema.

**2. Clone o repositório (opcional):**
```bash
git clone git@github.com:JuanBailke/Assistente-Virtual.git
cd assistente-virtual
```

**3. Instale as dependências:**

Crie um arquivo chamado `requirements.txt` com o conteúdo abaixo e execute o `pip` para instalar todas as bibliotecas de uma vez:
```text
SpeechRecognition>=3.8.1
PyAudio>=0.2.11
gTTS>=2.2.3
playsound==1.2.2
wikipedia-api>=0.6.0
```
Agora, instale-as com o comando:
```bash
pip install -r requirements.txt
```
> **Atenção:** A instalação da biblioteca `PyAudio` pode apresentar erros em alguns sistemas. Caso ocorra, consulte a documentação específica para seu sistema operacional ou tente alternativas como `pipwin` no Windows.

---

## ▶️ Como Usar

Com o ambiente configurado, basta executar o script principal:

```bash
python assistente.py
```

O programa irá iniciar, ajustar-se ao ruído ambiente do seu microfone e, em seguida, estará pronto para receber seus comandos de voz.

### Exemplos de Comandos:

* _"Pesquisar por Brasil na Wikipedia"_
* _"Abrir o YouTube"_
* _"Onde fica a farmácia mais próxima?"_
* _"Encerrar"_

---

## 👨‍💻 Autor

Projeto desenvolvido por [Juan Bailke](https://www.linkedin.com/in/juan-felipe-cavalari-bailke).