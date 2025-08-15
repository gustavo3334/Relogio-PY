import tkinter as tk
import time


def atualizar_tempo():
    tempo_atual = time.strftime("%H:%M:%S")  # as % é horas, minutos e segundos
    texto.config(text=tempo_atual)
    janela.after(1000, atualizar_tempo)  # atualiz a cada segundo


# Janela principal
janela = tk.Tk()
janela.title("Contador de Tempo")
janela.geometry("600x350")
janela.config(bg="black")

# Mostrar o tempo
texto = tk.Label(
    janela,
    font=("Arial", 20),
    bg="black",
    fg="white"
)
texto.pack(anchor="center")

# inicar o tempo
atualizar_tempo()

# principal
janela.mainloop()
