from gtts import gTTS
text = "hola como estas aprendiendo a programar en python"
tts = gTTS(text=text, lang='es')
tts.save("hola.mp3")
print("Archivo de audio generado exitosamente.")