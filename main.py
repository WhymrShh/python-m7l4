import sounddevice as sd
import random
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

point = 0
hearts = 3

if hearts <= 0:
    print("Oyun bitti! Puanınız:", point)
    exit()

while True:    
    if hearts <= 0:
        print("Oyun bitti! Puanınız:", point)
        exit()

    words_for_levels = {
        "kolay": ["cat", "dog", "apple", "milk", "sun"],
        "orta": ["banana", "school", "friend", "window", "yellow"],
        "zor": ["technology", "university", "information", "pronunciation", "imagination"]
    }

    level = input("Zorluk seviyesini seçin (kolay, orta, zor): ")

    if level not in words_for_levels:
        print("Geçersiz seviye. Lütfen 'kolay', 'orta' veya 'zor' seçin.")
        exit()
    words = words_for_levels[level]
    random_word = random.choice(words)
    print(f"Seçilen kelime: {random_word}")



    duration = 5  # kayıt saniyeleri
    sample_rate = 44100

    print("Şimdi konuşun... 🗣️")
    recording = sd.rec(
    int(duration * sample_rate), # kaydedilecek örnek sayısı
    samplerate=sample_rate,      # örnekleme hızı
    channels=1,                  # 1, mono kayıt anlamına gelir.
    dtype="int16")               # kayıtlı örnekler için veri türü
    sd.wait()  # kayıt bitene kadar beklemek

    wav.write("output.wav", sample_rate, recording)
    print("Kayıt tamamlandı, şimdi tanıma işlemi devam ediyor...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="tr")
        print("Şunu söylediniz:", text)
        translator = Translator()
        translated = translator.translate(text, dest='tr')  # buradaki 'tr' Türkçe için bir koddur
        print("🌍 Türkçe'ye çeviri:", translated.text)
        translated_random_word = translator.translate(random_word, dest='tr')
        if translated.text.lower() == translated_random_word.text.lower():
            print("Tebrikler! Doğru kelimeyi söylediniz.🥳🎉")
            point += 1
            print(f"Puanınız: {point}")
        else:
            print("Maalesef, yanlış kelime💔. Doğru kelime:", translated_random_word.text)
            hearts -= 1
            print(f"Kalan canınız: {hearts}")
    except sr.UnknownValueError:
        print("Anlaşılamayan metin.")
    except sr.RequestError as e:
        print("Tanıma hatası; {0}".format(e))


