# Transcrição de Áudio em Python

Este projeto contém um script simples (`transcribe.py`) para transcrever áudio em português usando a API pública do Google (biblioteca `SpeechRecognition`). Ele converte automaticamente arquivos MP3 para WAV usando `pydub`/FFmpeg e imprime a transcrição no terminal.

Observação: a transcrição via Google requer conexão com a internet e pode ter limitações. Para uma opção 100% offline, podemos habilitar novamente o motor Faster-Whisper (já incluído em `requirements.txt`).

## Requisitos
- macOS com Homebrew
- Python 3.11 (`brew install python@3.11`)
- FFmpeg (`brew install ffmpeg`)
- Conexão com a internet (para o motor Google)

## Instalação
Crie e use um ambiente virtual com Python 3.11:
```bash
cd /Users/paulocesar/Programas/speech
brew install python@3.11 ffmpeg
python3.11 -m venv .venv311
./.venv311/bin/pip install --upgrade pip setuptools wheel
./.venv311/bin/pip install -r requirements.txt
```
Opcionalmente, ative o venv:
```bash
source .venv311/bin/activate
pip install -r requirements.txt
```

## Uso
Por padrão, o script usa o arquivo `audio.mp3` na raiz do projeto e gera um `audio.wav` temporário.

Execute:
```bash
./.venv311/bin/python transcribe.py
```
Resultado esperado:
- O script converte `audio.mp3` para `audio.wav` automaticamente.
- Realiza a transcrição em `pt-BR` e imprime o texto no terminal.

### Alterar idioma
Edite o arquivo `transcribe.py` e ajuste:
```python
texto = r.recognize_google(audio_data, language='pt-BR') # pode-se subtituir por 'en-US'
```
Use, por exemplo, `en-US` para inglês.

### Usar outro arquivo de áudio
- Renomeie/coloque seu arquivo como `audio.mp3` na raíz do projeto; ou
- Edite a variável `audio_file = "audio.mp3"` dentro de `transcribe.py` para apontar para o seu arquivo.

## Alternativa offline (opcional)
O projeto também inclui `faster-whisper` em `requirements.txt`. Caso queira uma solução 100% offline (sem depender da internet) e com saída em TXT/SRT/VTT, posso reativar o CLI anterior baseado em Faster-Whisper. Basta solicitar que eu unifique o script com opção `--engine google|whisper`.

## Solução de problemas
- "ModuleNotFoundError": garanta que está usando o venv 3.11 (`source .venv311/bin/activate`) e que instalou as dependências.
- Conversão MP3→WAV falhou: confirme que o FFmpeg está instalado (`brew install ffmpeg`).
- Erros de rede ao transcrever: verifique sua conexão com a internet (o motor Google precisa de acesso).
