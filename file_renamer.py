import os
import tkinter as tk
from tkinter import filedialog, messagebox

import ttkbootstrap as tb
from tkinterdnd2 import DND_FILES, TkinterDnD


def rename_files(folder_path, prefix="", suffix="", replace_spaces=True, dry_run=False):
    """Renames all files in a folder according to the given rules."""
    renamed_files = []
    try:
        # Check if folder exists
        if not os.path.exists(folder_path):
             return []
             
        for filename in sorted(os.listdir(folder_path)):
            old_path = os.path.join(folder_path, filename)
            if os.path.isdir(old_path):
                continue

            name, ext = os.path.splitext(filename)
            new_name = name
            if replace_spaces:
                new_name = new_name.replace(" ", "_")
            new_name = f"{prefix}{new_name}{suffix}{ext}"

            new_path = os.path.join(folder_path, new_name)

            if dry_run:
                renamed_files.append((filename, new_name))
            else:
                os.rename(old_path, new_path)
                renamed_files.append((filename, new_name))
    except Exception as e:
        print(f"Error processing files: {e}")
        return []
        
    return renamed_files


class FileRenamerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌓 File Renamer — Dark Mode")
        self.root.geometry("600x480") # Slightly taller to ensure fit
        self.root.resizable(False, False)

        self.folder_path = tk.StringVar()
        self.prefix = tk.StringVar()
        self.suffix = tk.StringVar()
        self.replace_spaces = tk.BooleanVar(value=True)

        self.create_widgets()
        self.enable_drag_and_drop()

    def create_widgets(self):
        # Header
        tb.Label(self.root, text="Select or Drag Folder Here:",
                 font=("Segoe UI", 12, "bold")).pack(pady=10)

        # Folder Selection Frame
        frame = tb.Frame(self.root)
        frame.pack(pady=5, padx=20, fill=tk.X)
        
        # Centering the entry and button
        input_container = tb.Frame(frame)
        input_container.pack(anchor=tk.CENTER)

        self.folder_entry = tb.Entry(input_container, textvariable=self.folder_path, width=50)
        self.folder_entry.pack(side=tk.LEFT, padx=5)
        tb.Button(
            input_container, text="Browse", bootstyle="info", command=self.browse_folder
        ).pack(side=tk.LEFT)

        # Options Frame
        options_frame = tb.Frame(self.root)
        options_frame.pack(pady=10)

        # Prefix
        tb.Label(options_frame, text="Prefix:").grid(row=0, column=0, padx=5, sticky="e")
        tb.Entry(options_frame, textvariable=self.prefix, width=30).grid(
            row=0, column=1, padx=5, pady=2
        )

        # Suffix
        tb.Label(options_frame, text="Suffix:").grid(row=1, column=0, padx=5, sticky="e")
        tb.Entry(options_frame, textvariable=self.suffix, width=30).grid(
            row=1, column=1, padx=5, pady=2
        )

        # Checkbox
        tb.Checkbutton(self.root, text="Replace spaces with underscores",
                       variable=self.replace_spaces, bootstyle="round-toggle").pack(pady=10)

        # Action Buttons
        btn_frame = tb.Frame(self.root)
        btn_frame.pack(pady=5)
        tb.Button(
            btn_frame, text="Preview", bootstyle="primary", command=self.preview
        ).pack(side=tk.LEFT, padx=10)
        tb.Button(
            btn_frame, text="Apply Changes", bootstyle="success", command=self.apply
        ).pack(side=tk.LEFT, padx=10)

        # Preview Area
        self.preview_box = tk.Text(self.root, height=10, width=70, bg="#2b2b2b", fg="#dcdcdc", 
                                   insertbackground="white", relief="flat", padx=5, pady=5)
        self.preview_box.pack(pady=10, padx=20)
        self.preview_box.config(state=tk.DISABLED)

    def enable_drag_and_drop(self):
        """Allow users to drag & drop folders into the entry box."""
        try:
            self.folder_entry.drop_target_register(DND_FILES)
            self.folder_entry.dnd_bind('<<Drop>>', self.on_drop)
        except Exception as e:
            print(f"Drag and drop initialization failed: {e}")

    def on_drop(self, event):
        """Handle dropped folder path."""
        path = event.data.strip()
        # Handle curly braces often added by TkinterDnD for paths with spaces
        if path.startswith('{') and path.endswith('}'):
            path = path[1:-1]
            
        if os.path.isdir(path):
            self.folder_path.set(path)
            # Optional: Auto-preview on drop
            # self.preview() 
        else:
            messagebox.showerror("Invalid Drop", "Please drop a folder, not a file.")

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)

    def preview(self):
        folder = self.folder_path.get()
        if not folder:
            messagebox.showerror("Error", "Please select a folder.")
            return

        files = rename_files(folder, self.prefix.get(), self.suffix.get(),
                             self.replace_spaces.get(), dry_run=True)

        self.preview_box.config(state=tk.NORMAL)
        self.preview_box.delete("1.0", tk.END)
        if not files:
             self.preview_box.insert(tk.END, "No files found or no changes needed.")
        else:
            for old, new in files:
                self.preview_box.insert(tk.END, f"{old} → {new}\n")
        self.preview_box.config(state=tk.DISABLED)

    def apply(self):
        folder = self.folder_path.get()
        if not folder:
            messagebox.showerror("Error", "Please select a folder.")
            return

        files_to_rename = rename_files(folder, self.prefix.get(), self.suffix.get(),
                                     self.replace_spaces.get(), dry_run=True)
        
        if not files_to_rename:
            messagebox.showinfo("Info", "No files to rename.")
            return

        confirm = messagebox.askyesno(
            "Confirm Rename",
            f"Are you sure you want to rename {len(files_to_rename)} files?",
        )
        if confirm:
            files = rename_files(folder, self.prefix.get(), self.suffix.get(),
                                 self.replace_spaces.get(), dry_run=False)
            messagebox.showinfo("Done", f"{len(files)} files renamed successfully!")
            self.preview_box.config(state=tk.NORMAL)
            self.preview_box.delete("1.0", tk.END)
            for old, new in files:
                self.preview_box.insert(tk.END, f"[RENAMED] {old} → {new}\n")
            self.preview_box.config(state=tk.DISABLED)


if __name__ == "__main__":
    # Create dark mode window using ttkbootstrap
    # TkinterDnD.Tk() is required for drag and drop
    # We wrap it with ttkbootstrap style
    
    # Note: TkinterDnD.Tk might conflict with tb.Window if not careful, 
    # but tb.Style can be applied to any root.
    
    try:
        root = TkinterDnD.Tk()
        style = tb.Style("superhero") 
        app = FileRenamerApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Failed to start application: {e}")
        input("Press Enter to exit...")
