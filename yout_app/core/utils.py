from re import search
from yt_dlp import YoutubeDL

def validar_url(url):
    verifica = r"^(?:https?:\/\/)?(?:www\.|m\.)?(?:youtu\.be\/|youtube\.com\/(?:embed\/|v\/|watch\?v=|watch\?.+&v=|shorts\/|live\/))([\w-]{11})"
    return bool(search(verifica, url))

class QuietLogger:
    def debug(self,msg):
        pass
    def warning(self,msg):
        pass
    def erro(self,msg):
        pass

def titulo(link):   
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "logger": QuietLogger(),
        "skip_download": True,
    }
    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(link, download=False)
            titulo_video = info.get("title") or "Título indisponível"

        return titulo_video  # Retorna APENAS o nome do vídeo
    except Exception as e:
        return f"Erro: {e}"

Url = input("Digite o link do youtube: ")
if validar_url(Url):
    print("O link é valido")
    print(titulo(Url))
else:
    print("O link é invalido")