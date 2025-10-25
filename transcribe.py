import os
import sys
from pydub import AudioSegment
import speech_recognition as sr


def ensure_wav(input_path: str) -> str:
    """Converte automaticamente para WAV se o arquivo não for WAV.
    Retorna o caminho do WAV gerado (ou o próprio input se já for WAV).
    """
    base, ext = os.path.splitext(input_path)
    ext = ext.lower()
    if ext == ".wav":
        return input_path
    wav_path = f"{base}.wav"
    try:
        audio = AudioSegment.from_file(input_path)
        audio.export(wav_path, format="wav")
    except Exception as e:
        print(f"Falha ao converter '{input_path}' para WAV: {e}", file=sys.stderr)
        sys.exit(1)
    return wav_path


def main():
    # Altere este nome conforme necessário
    audio_file = input("Digite o nome do arquivo de audio mp3/mp4:")

    if not os.path.exists(audio_file):
        print(f"Erro: Arquivo '{audio_file}' não encontrado.")
        sys.exit(1)

    # Garante que teremos um WAV compatível com SpeechRecognition
    wav_path = ensure_wav(audio_file)

    r = sr.Recognizer()
    try:
        with sr.AudioFile(wav_path) as source:
            print(f"Processando áudio: {audio_file} -> {wav_path}")
            audio_data = r.record(source)
        # Idioma ajustado para pt-BR; altere se desejar outro idioma
        texto = r.recognize_google(audio_data, language='en-US')
        print("\n--- Transcrição ---")
        print(texto)
        print("-------------------")
    except sr.UnknownValueError:
        print("A API do Google Speech Recognition não conseguiu entender o áudio.")
    except sr.RequestError as e:
        print(f"Não foi possível solicitar resultados da API do Google Speech Recognition; {e}")


if __name__ == "__main__":
    main()