import speech_recognition as sr
import os
import webbrowser

def executar_comando(texto):
    """
    Interpreta o texto e executa um comando no computador.
    """
    texto = texto.lower() # Converte para minúsculas

    # --- Comandos para abrir sites ---


    if "navegador" in texto:
        print("Entendido. Abrindo o navegador...")
        webbrowser.open("microsoft-edge://")
        return
    

    elif "youtube" in texto:
        print("Entendido. Abrindo o YouTube...")
        webbrowser.open("https://www.youtube.com")
        return
    

    elif "github" in texto:
        print("Entendido. Abrindo o GitHub...")
        webbrowser.open("https://github.com")
        return
    
    elif "descomplica" in texto:
        print("Entendido. Abrindo o Descomplica...")
        webbrowser.open("https://aulas.descomplica.com.br/graduacao")
        return

    # --- Comandos para abrir programas ---


    
    elif "calculadora" in texto:
        print("Entendido. Abrindo a Calculadora...")
        os.system("calc")
        return
    
    elif "explorador de arquivos" in texto or "meus documentos" in texto:
        print("Entendido. Abrindo o Explorador de Arquivos...")
        os.system("explorer")
        return
    

        
    elif "bloco de notas" in texto or "criar anotação" in texto:
        print("Entendido. Abrindo o Bloco de Notas...")
        os.system("notepad")
        return
    


     

    # Se nenhum comando for reconhecido
    print("Comando não compreendido. Tente novamente.")




r = sr.Recognizer()

with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source)
    print("Pode falar! Estou ouvindo...")
    audio = r.listen(source)
    
    try:
        texto_reconhecido = r.recognize_google(audio, language='pt-BR')
        print(f"Você disse: '{texto_reconhecido}'")
        
        # Chama a nova função para EXECUTAR o comando no PC
        executar_comando(texto_reconhecido)
        
    except sr.UnknownValueError:
        print("Desculpe, não consegui entender o que você disse.")
    except sr.RequestError as e:
        print(f"Erro na API do Google; {e}")