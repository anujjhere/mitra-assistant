import speech_recognition as sr

for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(index, name)

recognizer = sr.Recognizer()
with sr.Microphone() as source:
    print("Speak for 5 seconds...")
    audio = recognizer.record(source, duration=5)

with open("mic_test.wav", "wb") as file:
    file.write(audio.get_wav_data())