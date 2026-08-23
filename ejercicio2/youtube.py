import yt_dlp

def descargar_video(url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        # Habilita componentes remotos para resolver los retos de JS de YouTube
        'remote_components': ['ejs:github'],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == '__main__':
    video_url = input("Ingrese la URL del video de YouTube: ")
    descargar_video(video_url)