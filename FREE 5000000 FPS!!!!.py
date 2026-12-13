import tkinter as tk

def generate():
    output.delete("1.0", tk.END)

    a = "i"
    b = "JUST KIDDING IT DOES NOT GIVE 5000000 FPS HAHAHAHAHAHAHAHAHAHAH"
    repeat_count = 100_000
    chunk_size = 5_000

    def write_repeated(text, count):
        for start in range(0, count, chunk_size):
            amount = min(chunk_size, count - start)
            output.insert(tk.END, text * amount)
            root.update_idletasks()

    write_repeated(a, repeat_count)
    output.insert(tk.END, "\n\n")
    write_repeated(a, repeat_count)
    output.insert(tk.END, "\n\n")
    write_repeated(b, 500)  # Final output: JUST KIDDING IT DOES NOT GIVE 5000000 FPS HAHAHAHAHAHAHAHAHAHAH's 500

root = tk.Tk()
root.title("FREE 5000000 FPS")
root.geometry("900x600")
root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

output = tk.Text(root, wrap="char", width=100, height=30)
scrollbar = tk.Scrollbar(root, orient="vertical", command=output.yview)
output.configure(yscrollcommand=scrollbar.set)

output.grid(row=0, column=0, sticky="nsew", padx=(10, 0), pady=10)
scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 10), pady=10)

tk.Button(root, text="YOUR PC WILL GET 5000000 FPS", command=generate).grid(
    row=1, column=0, columnspan=2, pady=(0, 10)
)

root.mainloop()
