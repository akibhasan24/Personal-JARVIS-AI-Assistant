const commandInput = document.getElementById("command");
const executeButton = document.getElementById("executeButton");
const statusText = document.getElementById("status");


// ============================================================
// MICROPHONE BUTTON
// ============================================================

const micButton = document.createElement("button");

micButton.id = "micButton";
micButton.innerHTML = "🎙️ MIC";
micButton.title = "Voice Command";

executeButton.parentNode.insertBefore(
    micButton,
    executeButton
);


// ============================================================
// SEND COMMAND TO JARVIS
// ============================================================

async function sendCommand(command) {

    if (!command) {
        return;
    }

    statusText.textContent = "PROCESSING COMMAND...";

    executeButton.textContent = "PROCESSING";
    executeButton.disabled = true;

    micButton.disabled = true;
    commandInput.disabled = true;

    try {

        const response = await fetch("/command", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                command: command
            })
        });


        const data = await response.json();


        if (data.success) {

            statusText.textContent = data.response;

        } else {

            statusText.textContent =
                data.response || "COMMAND FAILED";
        }


    } catch (error) {

        console.error("JARVIS ERROR:", error);

        statusText.textContent =
            "CONNECTION ERROR";
    }


    executeButton.textContent = "EXECUTE";

    executeButton.disabled = false;
    micButton.disabled = false;
    commandInput.disabled = false;
}


// ============================================================
// TEXT COMMAND
// ============================================================

async function executeCommand() {

    const command = commandInput.value.trim();

    if (!command) {

        statusText.textContent =
            "PLEASE ENTER A COMMAND";

        return;
    }

    await sendCommand(command);

    commandInput.value = "";
}


executeButton.addEventListener(
    "click",
    executeCommand
);


commandInput.addEventListener(
    "keydown",
    function (event) {

        if (event.key === "Enter") {

            executeCommand();
        }
    }
);


// ============================================================
// VOICE RECOGNITION
// ============================================================

const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;


if (!SpeechRecognition) {

    micButton.disabled = true;

    micButton.innerHTML = "🎙️ NOT SUPPORTED";

    console.log(
        "Speech Recognition is not supported by this browser."
    );

} else {

    const recognition = new SpeechRecognition();

    recognition.lang = "en-US";

    recognition.continuous = false;

    recognition.interimResults = false;


    // ========================================================
    // MIC BUTTON
    // ========================================================

    micButton.addEventListener(
        "click",
        function () {

            statusText.textContent =
                "LISTENING... SPEAK NOW";

            micButton.innerHTML =
                "🔴 LISTENING";

            micButton.disabled = true;

            recognition.start();
        }
    );


    // ========================================================
    // VOICE RESULT
    // ========================================================

    recognition.addEventListener(
        "result",
        async function (event) {

            const transcript =
                event.results[0][0].transcript;

            console.log(
                "VOICE COMMAND:",
                transcript
            );


            commandInput.value =
                transcript;


            statusText.textContent =
                "COMMAND DETECTED";


            micButton.innerHTML =
                "🎙️ MIC";


            micButton.disabled = false;


            await sendCommand(transcript);


            commandInput.value = "";
        }
    );


    // ========================================================
    // LISTENING END
    // ========================================================

    recognition.addEventListener(
        "end",
        function () {

            micButton.innerHTML =
                "🎙️ MIC";

            micButton.disabled = false;

        }
    );


    // ========================================================
    // ERROR
    // ========================================================

    recognition.addEventListener(
        "error",
        function (event) {

            console.error(
                "MIC ERROR:",
                event.error
            );


            micButton.innerHTML =
                "🎙️ MIC";

            micButton.disabled = false;


            if (event.error === "not-allowed") {

                statusText.textContent =
                    "MICROPHONE PERMISSION DENIED";

            } else {

                statusText.textContent =
                    "VOICE RECOGNITION ERROR";
            }
        }
    );
}