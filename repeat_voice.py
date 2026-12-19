
import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import pyttsx3
import threading

engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

recognizer = sr.Recognizer()

def text_to_speech(text):
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    btn_listen.config(state="disabled")
    status_label.config(text="Escuchando...")

    def listen():
        try:
            with sr.Microphone() as microphone:
                recognizer.adjust_for_ambient_noise(
                    microphone, duration=1
                )

                audio = recognizer.listen(
                    microphone,
                    timeout=10,
                    phrase_time_limit=10
                )

            text = recognizer.recognize_google(
                audio, language="es-CO"
            )

            root.after(0, lambda: show_result(text))

        except sr.UnknownValueError:
            root.after(0, lambda: show_error(
                "No pude entender lo que dijiste."
            ))

        except sr.RequestError:
            root.after(0, lambda: show_error(
                "Error de conexion con el servicio."
            ))

        except sr.WaitTimeoutError:
            root.after(0, lambda: show_error(
                "No detecte ninguna voz."
            ))

        except Exception as e:
            root.after(0, lambda: show_error(str(e)))

    threading.Thread(target=listen, daemon=True).start()

def show_result(text):
    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, text)
    status_label.config(text="Voz reconocida correctamente")
    btn_listen.config(state="normal")

def show_error(message):
    status_label.config(text=message)
    btn_listen.config(state="normal")

def speak_text():
    text = text_box.get("1.0", tk.END).strip()

    if text:
        status_label.config(text="Reproduciendo voz...")
        threading.Thread(
            target=text_to_speech,
            args=(text,),
            daemon=True
        ).start()
    else:
        messagebox.showwarning(
            "Aviso", "Primero debes escribir o reconocer un texto."
        )

root = tk.Tk()
root.title("Reconocimiento y sintesis de voz")
root.geometry("650x500")
root.configure(bg="#eaf2ff")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Asistente de voz",
    font=("Arial", 24, "bold"),
    bg="#eaf2ff",
    fg="#174a8b"
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Habla y deja que Python repita tus palabras",
    font=("Arial", 12),
    bg="#eaf2ff",
    fg="#444444"
)
subtitle.pack(pady=5)

text_box = tk.Text(
    root,
    width=55,
    height=8,
    font=("Arial", 12),
    bg="white",
    fg="#222222",
    relief="flat",
    wrap="word"
)
text_box.pack(pady=20)

btn_listen = tk.Button(
    root,
    text="Hablar",
    font=("Arial", 13, "bold"),
    bg="#2878d0",
    fg="white",
    width=20,
    height=2,
    relief="flat",
    command=speech_to_text
)
btn_listen.pack(pady=8)

btn_speak = tk.Button(
    root,
    text="Reproducir voz",
    font=("Arial", 13, "bold"),
    bg="#174a8b",
    fg="white",
    width=20,
    height=2,
    relief="flat",
    command=speak_text
)
btn_speak.pack(pady=8)

status_label = tk.Label(
    root,
    text="Listo para comenzar",
    font=("Arial", 10),
    bg="#eaf2ff",
    fg="#555555"
)
status_label.pack(pady=15)

root.mainloop()
