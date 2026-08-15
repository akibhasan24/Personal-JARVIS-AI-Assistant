import webbrowser
import subprocess
from datetime import datetime
from urllib.parse import quote

from voice.assistant import speak, listen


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

    expression = expression.replace("plus", "+")
    expression = expression.replace("minus", "-")
    expression = expression.replace("times", "*")
    expression = expression.replace("multiplied by", "*")
    expression = expression.replace("divided by", "/")

    try:

        allowed = "0123456789+-*/(). "

        if not all(char in allowed for char in expression):
            return None

        return eval(
            expression,
            {"__builtins__": {}},
            {}
        )

    except:

        return None


# ============================================================
# COMMAND HANDLER
# ============================================================

def handle_command(command):

    command = command.lower().strip()


    # ========================================================
    # JARVIS IDENTITY
    # ========================================================

    if (
        "who are you" in command
        or "what are you" in command
    ):

        speak(
            "I am JARVIS, Akib's personal AI desktop assistant. "
            "I can help Akib control his computer, open applications, "
            "search the web, calculate things, and perform useful tasks."
        )


    # ========================================================
    # WHO IS AKIB
    # ========================================================

    elif (
        "who is akib" in command
        or "who's akib" in command
        or "tell me about akib" in command
        or "about akib" in command
    ):

        speak(
            "Akib Hasan is a Software Engineering student. "
            "He is interested in software development, web development, "
            "artificial intelligence, and machine learning. "
            "I am his personal desktop assistant."
        )


    # ========================================================
    # CREATOR
    # ========================================================

    elif (
        "who created you" in command
        or "who made you" in command
    ):

        speak(
            "I was created as a personal JARVIS project by Akib Hasan."
        )


    # ========================================================
    # GREETINGS
    # ========================================================

    elif (
        "hello" in command
        or "hi jarvis" in command
        or "hello jarvis" in command
    ):

        speak(
            "Hello, Akib. JARVIS is online and ready."
        )


    elif "good morning" in command:

        speak(
            "Good morning, Akib. JARVIS is online and ready."
        )


    elif "good afternoon" in command:

        speak(
            "Good afternoon, Akib. How can I help you?"
        )


    elif "good evening" in command:

        speak(
            "Good evening, Akib. JARVIS is ready."
        )


    elif "good night" in command:

        speak(
            "Good night, Akib. Have a good rest."
        )


    # ========================================================
    # THANK YOU
    # ========================================================

    elif (
        "thank you" in command
        or "thanks" in command
        or "thank you jarvis" in command
        or "thanks jarvis" in command
    ):

        speak(
            "You're welcome, Akib."
        )


    # ========================================================
    # HOW ARE YOU
    # ========================================================

    elif "how are you" in command:

        speak(
            "I'm functioning normally and ready to assist you, Akib."
        )


    # ========================================================
    # ARE YOU READY
    # ========================================================

    elif "are you ready" in command:

        speak(
            "Always ready, Akib. What would you like me to do?"
        )


    # ========================================================
    # OPEN CHROME
    # ========================================================

    elif "open chrome" in command:

        speak(
            "Opening Chrome."
        )

        subprocess.Popen(
            "start chrome",
            shell=True
        )


    # ========================================================
    # OPEN NOTEPAD
    # ========================================================

    elif "open notepad" in command:

        speak(
            "Opening Notepad."
        )

        subprocess.Popen(
            "notepad.exe"
        )


    # ========================================================
    # OPEN CALCULATOR
    # ========================================================

    elif "open calculator" in command:

        speak(
            "Opening Calculator."
        )

        subprocess.Popen(
            "calc.exe"
        )


    # ========================================================
    # OPEN VS CODE
    # ========================================================

    elif (
        "open vs code" in command
        or "open visual studio code" in command
        or "open code" in command
    ):

        speak(
            "Opening Visual Studio Code."
        )

        subprocess.Popen(
            "code",
            shell=True
        )


    # ========================================================
    # OPEN FILE EXPLORER
    # ========================================================

    elif (
        "open file explorer" in command
        or "open explorer" in command
    ):

        speak(
            "Opening File Explorer."
        )

        subprocess.Popen(
            "explorer.exe"
        )


    # ========================================================
    # OPEN SETTINGS
    # ========================================================

    elif "open settings" in command:

        speak(
            "Opening Windows Settings."
        )

        subprocess.Popen(
            "start ms-settings:",
            shell=True
        )


    # ========================================================
    # OPEN GOOGLE
    # ========================================================

    elif "open google" in command:

        speak(
            "Opening Google."
        )

        webbrowser.open(
            "https://www.google.com"
        )


    # ========================================================
    # OPEN YOUTUBE
    # ========================================================

    elif "open youtube" in command:

        speak(
            "Opening YouTube."
        )

        webbrowser.open(
            "https://www.youtube.com"
        )


    # ========================================================
    # OPEN GITHUB
    # ========================================================

    elif "open github" in command:

        speak(
            "Opening GitHub."
        )

        webbrowser.open(
            "https://github.com"
        )


    # ========================================================
    # OPEN PORTFOLIO
    # ========================================================

    elif "open portfolio" in command:

        speak(
            "Opening your portfolio."
        )

        webbrowser.open(
            "https://akib-portfolio-coral.vercel.app/"
        )


    # ========================================================
    # SEARCH YOUTUBE
    # ========================================================

    elif "search youtube" in command:

        search_query = command.replace(
            "search youtube",
            ""
        ).strip()

        if search_query:

            speak(
                f"Searching YouTube for {search_query}."
            )

            url = (
                "https://www.youtube.com/results?search_query="
                + quote(search_query)
            )

            webbrowser.open(url)

        else:

            speak(
                "What should I search for?"
            )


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

            speak(
                f"Searching YouTube for {song}."
            )

            url = (
                "https://www.youtube.com/results?search_query="
                + quote(song)
            )

            webbrowser.open(url)

        else:

            speak(
                "Please tell me the song name."
            )


    # ========================================================
    # GOOGLE SEARCH
    # ========================================================

    elif "search google" in command:

        search_query = command.replace(
            "search google",
            ""
        ).strip()

        if search_query:

            speak(
                f"Searching Google for {search_query}."
            )

            url = (
                "https://www.google.com/search?q="
                + quote(search_query)
            )

            webbrowser.open(url)

        else:

            speak(
                "What should I search for?"
            )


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

            speak(
                f"The answer is {result}."
            )

        else:

            speak(
                "Sorry, I could not calculate that."
            )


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

        speak(
            f"The current time is {current_time}."
        )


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

        speak(
            f"Today is {current_date}."
        )


    # ========================================================
    # EXIT
    # ========================================================

    elif (
        "exit" in command
        or "goodbye" in command
        or "stop jarvis" in command
    ):

        speak(
            "JARVIS shutting down. Goodbye, Akib."
        )

        return False


    # ========================================================
    # UNKNOWN COMMAND
    # ========================================================

    else:

        speak(
            "I don't have a command for that yet."
        )


    return True


# ============================================================
# START JARVIS
# ============================================================

speak(
    "JARVIS is online. How can I help you, Akib?"
)

print()
print("=" * 60)
print("                 JARVIS COMMAND CENTER")
print("=" * 60)
print("Voice : Press ENTER and speak")
print("Text  : Type a command directly")
print("Exit  : Type exit or say stop JARVIS")
print("=" * 60)
print()


running = True


while running:

    print()
    print("Press ENTER for voice command.")
    print("Or type a command below.")

    user_input = input("Command: ").strip()


    # ========================================================
    # TEXT MODE
    # ========================================================

    if user_input:

        command = user_input.lower()


    # ========================================================
    # VOICE MODE
    # ========================================================

    else:

        command = listen()


    # ========================================================
    # PROCESS COMMAND
    # ========================================================

    if command:

        print(
            "You:",
            command
        )

        running = handle_command(command)