import subprocess
import os
import sys

# check is tmux installed

try:
    subprocess.check_output(["tmux", "-V"])
except subprocess.CalledProcessError:
    print("tmux is not installed. Trying to install it... \nTo install it, please type in your root password below:")
    subprocess.run(["sudo", "apt", "install", "tmux"], check=True)
    print("tmux installed successfully")
    
print("tmux is installed")

# create a simple gui using customtkinter
import customtkinter as ctk

def main():
    app = ctk.CTk()
    app.title("kmux - tmux launcher")
    app.geometry("500x500")

    helper_label = ctk.CTkLabel(app, text="Select a tmux session to launch")
    helper_label.pack(pady=5)

    try:
        tmux_sessions = subprocess.check_output(["tmux", "ls"]).decode("utf-8").splitlines()
    except subprocess.CalledProcessError:
        tmux_sessions = []

    print("DEBUG: tmux_sessions = ", tmux_sessions)

    for session in tmux_sessions:
        session_name = session.split(":")[0]
        
        frame = ctk.CTkFrame(app)
        frame.pack(pady=2, padx=10, fill="x")

        session_label = ctk.CTkLabel(frame, text=session_name)
        session_label.pack(side="left", padx=5)

        attach_button = ctk.CTkButton(frame, text="Attach", command=lambda s=session_name: subprocess.Popen(["konsole", "-e", "tmux", "attach", "-d", "-t", s]))
        attach_button.pack(side="left", padx=5, expand=True, fill="x")

        detach_button = ctk.CTkButton(frame, text="Detach", command=lambda s=session_name: subprocess.Popen(["tmux", "detach-client", "-s", s]))
        detach_button.pack(side="left", padx=5, expand=True, fill="x")

    new_button = ctk.CTkButton(app, text="New tmux session", command=lambda: subprocess.Popen(["konsole", "-e", "tmux", "new-session"]))
    new_button.pack(pady=5)

    def refresh():
        python = sys.executable
        os.execl(python, python, * sys.argv)

    refresh_button = ctk.CTkButton(app, text="Refresh", command=refresh)
    refresh_button.pack(pady=5)
    
    app.mainloop()

main()
