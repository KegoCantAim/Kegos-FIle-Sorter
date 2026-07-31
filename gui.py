import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from settings_manager import load_settings, save_settings
from main import organize


class OrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📁 Smart File Organizer")
        self.root.geometry("420x320")
        self.root.resizable(False, False)

        self.settings = load_settings()

        # Title
        title = tk.Label(root, text="Smart File Organizer",
                         font=("Segoe UI", 16, "bold"))
        title.pack(pady=15)

        # Folder selection
        folder_frame = tk.Frame(root)
        folder_frame.pack(pady=5, padx=20, fill="x")

        tk.Label(folder_frame, text="Folder:").pack(anchor="w")
        self.folder_var = tk.StringVar(value=self.settings.get("folder") or "")
        folder_entry = tk.Entry(folder_frame, textvariable=self.folder_var)
        folder_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        tk.Button(folder_frame, text="Browse",
                  command=self.browse_folder).pack(side="right")

        # Interval
        interval_frame = tk.Frame(root)
        interval_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(interval_frame, text="Organize every:").pack(anchor="w")
        self.interval_var = tk.IntVar(value=self.settings.get("interval_minutes", 60))
        interval_options = [15, 30, 60, 120, 360, 720, 1440]
        interval_labels = ["15 min", "30 min", "1 hour", "2 hours",
                           "6 hours", "12 hours", "24 hours"]
        self.interval_combo = ttk.Combobox(
            interval_frame,
            values=interval_labels,
            state="readonly",
            width=15,
        )
        self.interval_combo.current(interval_options.index(
            self.interval_var.get()
        ) if self.interval_var.get() in interval_options else 2)
        self.interval_combo.pack(anchor="w", pady=2)

        # Enable/disable
        self.enabled_var = tk.BooleanVar(value=self.settings.get("enabled", True))
        tk.Checkbutton(root, text="Enable background organizing",
                       variable=self.enabled_var).pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="💾 Save", width=10,
                  command=self.save).pack(side="left", padx=5)
        tk.Button(btn_frame, text="▶ Organize Now", width=12,
                  command=self.run_now).pack(side="left", padx=5)

        # Status bar
        self.status = tk.Label(root, text="Ready", bd=1, anchor="w",
                               relief="sunken")
        self.status.pack(side="bottom", fill="x")

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_var.set(folder)

    def save(self):
        interval_labels = ["15 min", "30 min", "1 hour", "2 hours",
                           "6 hours", "12 hours", "24 hours"]
        interval_values = [15, 30, 60, 120, 360, 720, 1440]

        new_settings = {
            "folder": self.folder_var.get() or None,
            "interval_minutes": interval_values[
                interval_labels.index(self.interval_combo.get())
            ],
            "enabled": self.enabled_var.get(),
            "run_on_startup": self.settings.get("run_on_startup", False),
        }
        save_settings(new_settings)
        self.settings = new_settings
        self.status.config(text="✅ Settings saved! Scheduler will pick them up.")
        messagebox.showinfo("Saved",
                            "Settings saved!\nThe background scheduler will use them.")

    def run_now(self):
        try:
            moved = organize(folder=self.folder_var.get() or None, verbose=False)
            self.status.config(text=f"✅ Organized {moved} file(s)")
            messagebox.showinfo("Done", f"Organized {moved} file(s)!")
        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = OrganizerApp(root)
    root.mainloop()