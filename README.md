# FridaX Engine (Simply Manager writted in Python)

A simple Windows-based Python utility for managing some commonly used Frida-related tools and launching Frida scripts against Android devices or emulators.

The script provides a small interactive menu that makes it easier to install the required tools, list installed applications and launch a selected JavaScript script with Frida.

## Features

* ASCII banner at startup
* Interactive command-line menu
* Automatic installation of:

  * Frida Tools
  * Objection
  * reFlutter
* Check whether a tool is already installed
* List applications available through Frida
* Windows file picker for selecting `.js` scripts
* Launch a Frida script against a selected application package
* Separate command windows for tool installation and application listing

## Requirements

* Windows
* Python 3.x
* `pip`
* An Android device or emulator for using the Frida features
* Frida Server running on the target device/emulator when using the Frida tools

Python's `tkinter` module is also required for the JavaScript file selection dialog.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/micspn20/frida-x-engine.git
cd frida-x-engine
```

2. Install dependencies

```bash
pip install -r requirements.txt 
```

3. Run the script:

```bash
python main.py
```

The program will guide you through the available options.

## Usage

After starting the program, you'll see the main menu:

```text
Choose an option:

1. Install Frida
2. Frida-Tools Options
```

### Install Tools

Select `1` to access the tool installation menu:

```text
Choose a window tool:

1. Frida
2. Objection
3. reFlutter
4. Back
```

The script checks whether each tool is already available before attempting to install it.

### Frida Tools

Select `2` from the main menu to access the Frida options:

```text
Frida-Tool Options:

1. List installed applications
2. Select a JavaScript file
3. Back
```

#### List Applications

Option `1` runs:

```bash
frida-ps -Uai
```

This can be used to view applications and processes available through a connected Android device/emulator.

#### Run a JavaScript Script

Option `2` opens a Windows file selection dialog.

Select your `.js` file and enter the package name of the application you want to launch.

The script then executes:

```bash
frida -U -l script.js -f package.name
```

## Android Setup

For the Frida functionality to work correctly, the target Android device or emulator needs to be accessible through ADB and have a compatible Frida Server running.

You can verify the device connection with:

```bash
adb devices
```

Then verify that Frida can communicate with the device:

```bash
frida-ps -Uai
```

If the command successfully displays applications/processes, the connection is ready to use.

## Project Structure

A minimal setup can look like this:

```text
.
├── main.py
└── README.md
```

## Notes

The current version is designed primarily for Windows. Some commands, particularly the installation and separate command-window handling, rely on Windows-specific behavior.

Make sure the installed Frida tools and Frida Server versions are compatible with each other.

## Disclaimer

This project is intended for security research, application testing, debugging and educational purposes.

Only use Frida and related tools on devices and applications that you own or have explicit permission to test.

The author is not responsible for misuse of this software.
