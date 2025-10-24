import win32com.client

speaker = win32com.client.Dispatch("SAPI.SpVoice")

while True:
    s = input("Enter the word or sentence you want the computer to speak (or 'exit' to quit): ")
    
    if s.lower() == 'exit':
        break
    speaker.Speak(s)
