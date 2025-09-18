import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
import webbrowser
import wikipediaapi


# --- Módulo de Fala (Text-to-Speech) ---
def falar(texto):
    """Transforma texto em áudio e o reproduz."""
    try:
        tts = gTTS(text=texto, lang='pt-br')
        arquivo_audio = 'resposta.mp3'
        tts.save(arquivo_audio)
        playsound(arquivo_audio)
        os.remove(arquivo_audio)
    except Exception as e:
        print(f"Erro em 'falar': {e}")


# --- Módulo de Audição (Speech-to-Text) ---
def ouvir_comando():
    """Ouve o comando de voz e o transforma em texto."""
    reconhecedor = sr.Recognizer()
    with sr.Microphone() as source:
        print("Ajustando ruído ambiente...")
        reconhecedor.adjust_for_ambient_noise(source, duration=1)
        print("Pode falar...")
        audio = reconhecedor.listen(source)
    try:
        print("Reconhecendo...")
        comando = reconhecedor.recognize_google(audio, language='pt-BR')
        print(f"Você disse: {comando}\n")
        return comando.lower()
    except sr.UnknownValueError:
        falar("Desculpe, não entendi.")
        return None
    except sr.RequestError:
        falar("Estou sem conexão. Verifique sua internet.")
        return None


# --- Módulo Principal de Execução ---
def executar_comandos():
    """Ouve e executa os comandos."""
    # Configura a Wikipedia para português
    wiki_wiki = wikipediaapi.Wikipedia('SeuProjeto/1.0', 'pt')

    falar("Olá! Como posso ajudar?")

    while True:
        comando = ouvir_comando()

        if comando:
            if "abrir o youtube" in comando:
                falar("Abrindo o YouTube.")
                webbrowser.open("https://www.youtube.com")

            elif "pesquisar por" in comando:
                # Extrai o termo de busca de forma mais robusta
                termo = comando.replace("pesquisar por", "").replace("na wikipedia", "").strip()
                falar(f"Pesquisando por {termo} na Wikipedia.")
                pagina = wiki_wiki.page(termo)

                if pagina.exists():
                    # Pega as 2 primeiras frases do resumo
                    resumo = ". ".join(pagina.summary.split(". ")[:2]) + "."
                    print(f"Resumo: {resumo}")
                    falar(resumo)
                else:
                    falar(f"Desculpe, não encontrei resultados para {termo}.")

            elif "farmácia mais próxima" in comando:
                falar("Claro, mostrando a farmácia mais próxima no mapa.")
                webbrowser.open("https://www.google.com/maps/search/farmácia")

            elif "encerrar" in comando or "parar" in comando:
                falar("Encerrando. Até a próxima!")
                break


# --- Ponto de Entrada do Programa ---
if __name__ == "__main__":
    executar_comandos()