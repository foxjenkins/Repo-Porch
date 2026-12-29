"""Local desktop interface for Repo Porch."""
import tkinter as tk
from tkinter import filedialog, messagebox
from porch import scan, report

app = tk.Tk()
app.title("Repo Porch")
app.geometry("820x700")
app.minsize(650, 600)
navy, mint, paper = "#132f35", "#91eed1", "#f3f6f4"
app.configure(bg=paper)
header = tk.Frame(app, bg=navy, padx=26, pady=18)
header.pack(fill="x")
tk.Label(header, text="Repo Porch", font=("Segoe UI", 23, "bold"), bg=navy, fg="white").pack(side="left")
body = tk.Frame(app, bg=paper, padx=26)
body.pack(fill="both", expand=True)
status = tk.Label(body, bg=paper, fg=navy, font=("Segoe UI", 15, "bold"), anchor="w")
status.pack(fill="x", pady=(15, 5))
tk.Label(body, text="Checks filenames and nonzero size only. Review contents and permissions separately.",
         bg=paper, fg="#455d65", anchor="w").pack(fill="x")
grid = tk.Frame(body, bg=paper)
grid.pack(fill="both", expand=True, pady=12)
grid.columnconfigure(1, weight=1)
footer = tk.Frame(body, bg=paper)
footer.pack(fill="x", pady=(0, 18))
rows = []

def inspect(folder):
    global rows
    try:
        data = scan(folder)
    except OSError as error:
        messagebox.showerror("Could not scan", str(error))
        return
    rows = data
    from pathlib import Path
    status.config(text=f"{sum(r[1] for r in rows)} of {len(rows)} found   /   {Path(folder).name[:32]}")
    for child in grid.winfo_children():
        child.destroy()
    for i, (title, found, tip) in enumerate(rows):
        grid.rowconfigure(i, weight=1)
        for j, text in enumerate((title, "Found" if found else tip)):
            tk.Label(grid, text=text, anchor="w", justify="left", padx=10, bg="white",
                     font=("Segoe UI", 10, "bold" if not j else "normal"), wraplength=370,
                     fg=navy if not j else ("#087756" if found else "#834720")).grid(
                         row=i, column=j, sticky="nsew", pady=1)
    save.config(state="normal")

def choose():
    folder = filedialog.askdirectory()
    if folder:
        inspect(folder)

def export():
    path = filedialog.asksaveasfilename(defaultextension=".md", initialfile="porch-report.md",
                                        confirmoverwrite=False)
    if path:
        try:
            with open(path, "x", encoding="utf-8") as output:
                output.write(report(rows))
        except FileExistsError:
            messagebox.showinfo("File exists", "Choose a new filename to keep the existing report.")
        except OSError as error:
            messagebox.showerror("Could not save", str(error))

tk.Button(header, text="Choose folder", command=choose, bg=mint, fg=navy, padx=15, pady=6).pack(side="right")
save = tk.Button(footer, text="Save checklist", command=export, bg=navy, fg="white", padx=14, pady=6)
save.pack(side="right")
tk.Label(footer, text="Local scan   /   No uploads", bg=paper, fg=navy).pack(side="left")
from pathlib import Path
inspect(Path(__file__).resolve().parent)
app.mainloop()
