import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox


def scegli_cartella():
    path = filedialog.askdirectory()
    if path:
        cartella.set(path)


def avvia_conversione():
    src = cartella.get()

    if not src or not os.path.isdir(src):
        messagebox.showerror("Errore", "Seleziona una cartella valida")
        return

    out_dir = os.path.join(src, "OUTPUT")
    os.makedirs(out_dir, exist_ok=True)

    mp4_files = [f for f in os.listdir(src) if f.lower().endswith(".mp4")]

    if not mp4_files:
        messagebox.showinfo("Info", "Nessun file MP4 trovato")
        return

    for nome_file in mp4_files:
        input_path = os.path.join(src, nome_file)
        output_path = os.path.join(out_dir, nome_file)

        cmd = [
            "ffmpeg",
            "-y",
            "-i", input_path,
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "256k",
            output_path
        ]

        risultato = subprocess.run(cmd)

        if risultato.returncode != 0:
            messagebox.showerror(
                "Errore",
                f"Errore durante la conversione di:\n{nome_file}"
            )
            return

    messagebox.showinfo(
        "Completato",
        "Fatto!\nI file corretti sono nella cartella OUTPUT"
    )


# ===== GUI =====
root = tk.Tk()
root.title("Fix audio MP4 (stabile)")
root.geometry("420x180")
root.resizable(False, False)

cartella = tk.StringVar()

tk.Label(root, text="Cartella con i file MP4").pack(pady=10)
tk.Entry(root, textvariable=cartella, width=55).pack()
tk.Button(root, text="Sfoglia", command=scegli_cartella).pack(pady=5)

tk.Button(
    root,
    text="Converti (crea OUTPUT)",
    command=avvia_conversione,
    height=2
).pack(pady=15)

root.mainloop()
