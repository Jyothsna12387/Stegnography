import pyttsx3

def speak(text):
    engine = pyttsx3.init()

    # Get current speed
    rate = engine.getProperty('rate')

    # Reduce speed (default 200, slow = 120-150)
    engine.setProperty('rate', 140)

    # Optional: increase volume
    engine.setProperty('volume', 1.0)

    engine.say(f"The hidden character is {text}")
    engine.runAndWait()
