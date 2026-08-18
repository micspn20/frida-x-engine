import os
import time
import subprocess
import shutil
import tkinter as tk
from tkinter import filedialog


ascii_art = r"""
___________      .__    .___      ____  ___ ___________              .__               
\_   _____/______|__| __| _/____  \   \/  / \_   _____/ ____    ____ |__| ____   ____  
 |    __) \_  __ \  |/ __ |\__  \  \     /   |    __)_ /    \  / ___\|  |/    \_/ __ \ 
 |     \   |  | \/  / /_/ | / __ \_/     \   |        \   |  \/ /_/  >  |   |  \  ___/ 
 \___  /   |__|  |__\____ |(____  /___/\  \ /_______  /___|  /\___  /|__|___|  /\___  >
     \/                  \/     \/      \_/         \/     \//_____/         \/     \/ 
     
"""


terminal_width = shutil.get_terminal_size().columns

for line in ascii_art.splitlines():
    padding = (terminal_width - len(line)) // 2
    print(" " * max(padding, 0) + line)


input("\nPress ENTER to continue...")


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def is_tool_installed(tool):
    try:
        subprocess.run(
            [tool],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return True
    except FileNotFoundError:
        return False


def install_tool(tool):
    cmd = f'pip install {tool}'

    subprocess.Popen(
        f'start "Install {tool}" cmd /k "{cmd}"',
        shell=True
    )


def display_options():
    print("")
    print("\033[93mChoose an option:\033[0m")
    print("")
    print("1. Install Frida")
    print("2. Frida-Tools Options")
    print("")
    print(
        "\033[91mNote: Choose Frida-Tools Option when "
        "Frida-Server is up in your Device/Emulator.\033[0m"
    )
    print("")


def display_windows_tools_options():
    print("")
    print("\033[93mChoose a window tool:\033[0m")
    print("")
    print("1. Frida")
    print("2. Objection")
    print("3. reFlutter")
    print("4. Back")
    print("")


def frida_tool_options():
    print("")
    print("\033[93mFrida-Tool Options:\033[0m")
    print("")
    print("1. List installed applications")
    print("2. Select a JavaScript file")
    print("3. Back")
    print("")


def select_js_file():
    """
    Opens a Windows file selection dialog and allows
    the user to select a .js file.
    """

    root = tk.Tk()
    root.withdraw()

    root.attributes('-topmost', True)

    file_path = filedialog.askopenfilename(
        title="Select Frida JavaScript file",
        filetypes=[
            ("JavaScript files", "*.js"),
            ("All files", "*.*")
        ]
    )

    root.destroy()

    return file_path


def run_frida_tool_option(choice):

    # List installed applications
    if choice == "1":

        subprocess.Popen(
            'start "List Application" cmd /k "frida-ps -Uai"',
            shell=True
        )

        return

    elif choice == "2":

        print("")
        print("\033[93mOpening file selector...\033[0m")

        script_path = select_js_file()

        # User cancelled the dialog
        if not script_path:
            print("\033[91mNo script file selected.\033[0m")
            time.sleep(2)
            return

        print("")
        print(f"\033[92mSelected file:\033[0m {script_path}")
        print("")

        package_name = input(
            "\033[38;5;208m"
            "Enter the application package name: "
            "\033[0m"
        )

        if not package_name.strip():
            print("\033[91mInvalid package name.\033[0m")
            time.sleep(2)
            return

        print("")
        print("\033[93mStarting Frida...\033[0m")
        print("")

        subprocess.run([
            "frida",
            "-U",
            "-l",
            script_path,
            "-f",
            package_name
        ])

        return

    # Back
    elif choice == "3":
        return

    else:
        print("\033[91mInvalid choice.\033[0m")
        time.sleep(2)


if __name__ == "__main__":

    while True:

        clear_screen()
        display_options()

        choice = input(
            "\033[38;5;208mEnter your choice: \033[0m"
        )

        if choice == "1":

            while True:

                clear_screen()
                display_windows_tools_options()

                tool_choice = input(
                    "\033[38;5;208mEnter your choice: \033[0m"
                )

                if tool_choice == "1":

                    if is_tool_installed("frida"):
                        print("Frida is already installed.")
                    else:
                        install_tool("frida-tools")
                        print("Frida installed successfully.")

                    time.sleep(3)

                elif tool_choice == "2":

                    if is_tool_installed("objection"):
                        print("Objection is already installed.")
                    else:
                        install_tool("objection")
                        print("Objection installed successfully.")

                    time.sleep(3)

                elif tool_choice == "3":

                    if is_tool_installed("reFlutter"):
                        print("reFlutter is already installed.")
                    else:
                        install_tool("reFlutter")
                        print("reFlutter installed successfully.")

                    time.sleep(3)

                elif tool_choice == "4":
                    break

                else:
                    print("\033[91mInvalid choice.\033[0m")
                    time.sleep(1)

        elif choice == "2":

            while True:

                clear_screen()
                frida_tool_options()

                frida_choice = input(
                    "\033[38;5;208m"
                    "Enter your Frida tool choice: "
                    "\033[0m"
                )

                if frida_choice.strip().lower() == "back":
                    break

                if frida_choice == "3":
                    break

                run_frida_tool_option(frida_choice)

        else:

            print("\033[91mInvalid choice.\033[0m")
            time.sleep(2)
