import random
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5  # секунды записи
sample_rate = 44100

count = 0
errors = 0

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}
while True:
    level_choice = input("Выберите уровень: easy, medium, hard. Ваш ответ: ")
    word = random.choice(words_by_level[level_choice])
    print("У вас осталось: ", 3-errors, " количества права на ошибку." )
    print("Произнесите это слово на английский:", word)

    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-US").lower()
        print("Ты сказал:", text)

        #lang = input("Введите код языка для перевода (например, 'en' — английский, 'es' — испанский, 'it' — итальянский, 'pt' — португальский, 'pl' — польский, вы также можете переводить на любые другие языки): ")
        lang = 'en'
        translator = Translator()
        translated = translator.translate(word, dest=lang).text.lower()
        print("🌍 Перевод на", lang, "язык: ", translated)
        if text == translated:
            print("Верно")
            count += 1
            print("Количество очков:", count)
        else:
            print("Неверно")
            errors += 1
            print("Количество ошибок:", errors)
            if errors == 3:
                print("Вы проиграли.")
                break
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")

