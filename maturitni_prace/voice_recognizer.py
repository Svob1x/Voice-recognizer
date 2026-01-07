import socket
import speech_recognition as sr
import time
import keyboard

HOST = "127.0.0.1" # testovací IP adresa: 127.0.0.1 a 192.168.125.1
PORT = 55000

recognizer = sr.Recognizer()

def recognize_command():
    print("Drž MEZERNÍK a mluv... (ESC = konec)")

    while True:
        if keyboard.is_pressed("esc"):
            print("Ukončuji program...")
            return None

        if keyboard.is_pressed("space"):
            print("Naslouchám...")
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source, phrase_time_limit=5)

            print("Rozpoznávám...")
            try:
                text = recognizer.recognize_google(audio, language="cs-CZ").lower()
                print("Řekl jsi:", text)
                return text
            except sr.UnknownValueError:
                print("Nerozuměl jsem.")
                return ""
            except sr.RequestError as e:
                print("Chyba služby rozpoznávání:", e)
                return ""
        else:
            time.sleep(0.1)


def interpret_command(text):
    if "pozdrav" in text:
        return "wave"
    elif "minci" in text or "podej" in text or "mince" in text:
        return "give_coin"
    elif "propisku" in text or "zvedni" in text or "pero" in text or "propiska" in text:
        return "pick_pen"
    elif "zastav" in text or "stop" in text:
        return "stop"
    elif "ahoj" in text:
        return "hello"
    else:
        return "unknown"


# === Vytvoření a držení socketu po celou dobu ===
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    s.connect((HOST, PORT))
    print("Připojeno k YuMi.")
except Exception as e:
    print("Nelze se připojit:", e)
    exit()


# === Hlavní smyčka ===
while True:
    command_text = recognize_command()
    if command_text is None:   # ESC → konec
        break

    if not command_text:
        continue

    action = interpret_command(command_text)
    if action == "unknown":
        print("Tomuto příkazu nerozumím.")
        continue

    try:
        s.sendall(action.encode())
        print(f"→ Odeslán příkaz: {action}")
    except Exception as e:
        print("Chyba při odesílání:", e)
        break

    time.sleep(1)

s.close()
print("Odpojeno od robota.")
