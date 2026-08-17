import webbrowser
import subprocess
from datetime import datetime
from urllib.parse import quote

from flask import Flask, request, jsonify, send_from_directory

from voice.assistant import speak


# ============================================================
# CONFIGURATION
# ============================================================

FRONTEND_FOLDER = "fronted_jarvis_ui"


# ============================================================
# FLASK APP
# ============================================================

app = Flask(
    __name__,
    static_folder=FRONTEND_FOLDER,
    static_url_path=""
)


# ============================================================
# CALCULATOR
# ============================================================

def calculate_expression(command):

    expression = command.lower()

    words_to_remove = [
        "please calculate",
        "can you calculate",
        "calculate",
        "what is",
        "what's"
    ]

    for word in words_to_remove:
        expression = expression.replace(word, "")

    expression = expression.replace("multiplied by", "*")
    expression = expression.replace("divided by", "/")
    expression = expression.replace("plus", "+")
    expression = expression.replace("minus", "-")
    expression = expression.replace("times", "*")

    try:

        allowed = "0123456789+-*/(). "

        if not all(char in allowed for char in expression):
            return None

        return eval(
            expression,
            {"__builtins__": {}},
            {}
        )

    except Exception:

        return None


# ============================================================
# COMMAND HANDLER
# ============================================================

def handle_command(command):

    command = command.lower().strip()

    # ========================================================
    # IDENTITY
    # ========================================================

    if (
        "who are you" in command
        or "what are you" in command
    ):

        response = (
            "I am JARVIS, Akib's personal AI desktop assistant. "
            "I can help control the computer, open applications, "
            "search the web, calculate things, and perform useful tasks."
        )

        speak(response)
        return response


    # ========================================================
    # AKIB
    # ========================================================

    elif (
        "who is akib" in command
        or "who's akib" in command
        or "tell me about akib" in command
        or "about akib" in command
    ):

        response = (
            "Akib Hasan is a Software Engineering student. "
            "He is interested in software development, web development, "
            "artificial intelligence, and machine learning."
        )

        speak(response)
        return response


    # ========================================================
    # CREATOR
    # ========================================================

    elif (
        "who created you" in command
        or "who made you" in command
    ):

        response = (
            "I was created as a personal JARVIS project by Akib Hasan."
        )

        speak(response)
        return response


    # ========================================================
    # GREETINGS
    # ========================================================

    elif (
        "hello" in command
        or "hi jarvis" in command
        or "hello jarvis" in command
    ):

        response = "Hello, Akib. JARVIS is online and ready."

        speak(response)
        return response


    elif "good morning" in command:

        response = "Good morning, Akib. JARVIS is online and ready."

        speak(response)
        return response


    elif "good afternoon" in command:

        response = "Good afternoon, Akib. How can I help you?"

        speak(response)
        return response


    elif "good evening" in command:

        response = "Good evening, Akib. JARVIS is ready."

        speak(response)
        return response


    elif "good night" in command:

        response = "Good night, Akib. Have a good rest."

        speak(response)
        return response


    # ========================================================
    # THANK YOU
    # ========================================================

    elif (
        "thank you" in command
        or "thanks" in command
        or "thank you jarvis" in command
        or "thanks jarvis" in command
    ):

        response = "You're welcome, Akib."

        speak(response)
        return response


    # ========================================================
    # HOW ARE YOU
    # ========================================================

    elif "how are you" in command:

        response = (
            "I'm functioning normally and ready to assist you, Akib."
        )

        speak(response)
        return response


    # ========================================================
    # READY
    # ========================================================

    elif "are you ready" in command:

        response = (
            "Always ready, Akib. What would you like me to do?"
        )

        speak(response)
        return response


    # ========================================================
    # OPEN CHROME
    # ========================================================

    elif "open chrome" in command:

        response = "Opening Chrome."

        speak(response)

        subprocess.Popen(
            "start chrome",
            shell=True
        )

        return response


    # ========================================================
    # OPEN NOTEPAD
    # ========================================================

    elif "open notepad" in command:

        response = "Opening Notepad."

        speak(response)

        subprocess.Popen(
            "notepad.exe"
        )

        return response


    # ========================================================
    # OPEN CALCULATOR
    # ========================================================

    elif "open calculator" in command:

        response = "Opening Calculator."

        speak(response)

        subprocess.Popen(
            "calc.exe"
        )

        return response


    # ========================================================
    # OPEN VS CODE
    # ========================================================

    elif (
        "open vs code" in command
        or "open visual studio code" in command
        or "open code" in command
    ):

        response = "Opening Visual Studio Code."

        speak(response)

        subprocess.Popen(
            "code",
            shell=True
        )

        return response


    # ========================================================
    # FILE EXPLORER
    # ========================================================

    elif (
        "open file explorer" in command
        or "open explorer" in command
    ):

        response = "Opening File Explorer."

        speak(response)

        subprocess.Popen(
            "explorer.exe"
        )

        return response


    # ========================================================
    # SETTINGS
    # ========================================================

    elif "open settings" in command:

        response = "Opening Windows Settings."

        speak(response)

        subprocess.Popen(
            "start ms-settings:",
            shell=True
        )

        return response


    # ========================================================
    # GOOGLE
    # ========================================================

    elif "open google" in command:

        response = "Opening Google."

        speak(response)

        webbrowser.open(
            "https://www.google.com"
        )

        return response


    # ========================================================
    # YOUTUBE
    # ========================================================

    elif "open youtube" in command:

        response = "Opening YouTube."

        speak(response)

        webbrowser.open(
            "https://www.youtube.com"
        )

        return response


    # ========================================================
    # GITHUB
    # ========================================================

    elif "open github" in command:

        response = "Opening GitHub."

        speak(response)

        webbrowser.open(
            "https://github.com"
        )

        return response


    # ========================================================
    # PORTFOLIO
    # ========================================================

    elif "open portfolio" in command:

        response = "Opening your portfolio."

        speak(response)

        webbrowser.open(
            "https://akib-portfolio-coral.vercel.app/"
        )

        return response


    # ========================================================
    # SEARCH YOUTUBE
    # ========================================================

    elif "search youtube" in command:

        search_query = command.replace(
            "search youtube",
            ""
        ).strip()

        if search_query:

            response = (
                f"Searching YouTube for {search_query}."
            )

            speak(response)

            url = (
                "https://www.youtube.com/results?search_query="
                + quote(search_query)
            )

            webbrowser.open(url)

            return response

        else:

            response = "What should I search for?"

            speak(response)

            return response


    # ========================================================
    # PLAY SONG
    # ========================================================

    elif (
        "play song" in command
        or "find song" in command
    ):

        song = command.replace(
            "play song",
            ""
        )

        song = song.replace(
            "find song",
            ""
        )

        song = song.strip()

        if song:

            response = f"Searching YouTube for {song}."

            speak(response)

            url = (
                "https://www.youtube.com/results?search_query="
                + quote(song)
            )

            webbrowser.open(url)

            return response

        else:

            response = "Please tell me the song name."

            speak(response)

            return response


    # ========================================================
    # GOOGLE SEARCH
    # ========================================================

    elif "search google" in command:

        search_query = command.replace(
            "search google",
            ""
        ).strip()

        if search_query:

            response = (
                f"Searching Google for {search_query}."
            )

            speak(response)

            url = (
                "https://www.google.com/search?q="
                + quote(search_query)
            )

            webbrowser.open(url)

            return response

        else:

            response = "What should I search for?"

            speak(response)

            return response


    # ========================================================
    # CALCULATOR
    # ========================================================

    elif (
        "calculate" in command
        or "plus" in command
        or "minus" in command
        or "times" in command
        or "divided by" in command
    ):

        result = calculate_expression(command)

        if result is not None:

            response = f"The answer is {result}."

            speak(response)

            return response

        else:

            response = "Sorry, I could not calculate that."

            speak(response)

            return response


    # ========================================================
    # TIME
    # ========================================================

    elif (
        "what time" in command
        or "current time" in command
        or "tell me the time" in command
        or "what is the time" in command
    ):

        current_time = datetime.now().strftime(
            "%I:%M %p"
        )

        response = (
            f"The current time is {current_time}."
        )

        speak(response)

        return response


    # ========================================================
    # DATE
    # ========================================================

    elif (
        "what date" in command
        or "today's date" in command
        or "what is the date" in command
        or "today date" in command
    ):

        current_date = datetime.now().strftime(
            "%B %d, %Y"
        )

        response = f"Today is {current_date}."

        speak(response)

        return response


    # ========================================================
    # EXIT
    # ========================================================

    elif (
        "exit" in command
        or "goodbye" in command
        or "stop jarvis" in command
    ):

        response = (
            "JARVIS shutting down. Goodbye, Akib."
        )

        speak(response)

        return response


    # ========================================================
    # UNKNOWN
    # ========================================================

    else:

        response = (
            "I don't have a command for that yet."
        )

        speak(response)

        return response


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    return send_from_directory(
        FRONTEND_FOLDER,
        "index.html"
    )


# ============================================================
# COMMAND API
# ============================================================

@app.route("/command", methods=["POST"])
def command_api():

    data = request.get_json()

    if not data:

        return jsonify({
            "success": False,
            "response": "No data received."
        }), 400


    command = data.get(
        "command",
        ""
    ).strip()


    if not command:

        return jsonify({
            "success": False,
            "response": "Please enter a command."
        }), 400


    print()
    print("WEB COMMAND:", command)


    try:

        response = handle_command(command)

        return jsonify({
            "success": True,
            "response": response
        })


    except Exception as error:

        print("ERROR:", error)

        return jsonify({
            "success": False,
            "response": "An error occurred while processing the command."
        }), 500


# ============================================================
# SERVER
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 60)
    print("                 JARVIS WEB SERVER")
    print("=" * 60)
    print()
    print("Frontend folder :", FRONTEND_FOLDER)
    print("Server URL      : http://127.0.0.1:5000")
    print()
    print("=" * 60)
    print()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )