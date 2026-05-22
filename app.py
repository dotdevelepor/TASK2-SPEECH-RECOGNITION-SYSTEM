import speech_recognition as sr

# Create recognizer
r = sr.Recognizer()

# Load audio file
with sr.AudioFile("audio.wav") as source:
    audio = r.record(source)

# Convert speech to text
text = r.recognize_google(audio)

# Print result
print("\nTranscribed Text:\n")
print(text)