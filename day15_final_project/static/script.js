
async function sendMessage() {
    const input = document.getElementById("question");
    const chatBox = document.getElementById("chat-box");
    const loading = document.getElementById("loading");
    const sendButton = document.getElementById("send-btn");

    const question = input.value.trim();

    if (!question) {
        alert("Please enter a question.");
        return;
    }

    addMessage(question, "user");
    input.value = "";
    loading.hidden = false;
    sendButton.disabled = true;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question: question })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Chat request failed");
        }

        addMessage(
            data.answer + "\n\nSources: " +
            (data.sources.length ? data.sources.join(", ") : "None"),
            "bot"
        );

    } catch (error) {
        addMessage("Error: " + error.message, "bot");
    } finally {
        loading.hidden = true;
        sendButton.disabled = false;
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}


function addMessage(message, type) {
    const chatBox = document.getElementById("chat-box");
    const div = document.createElement("div");

    div.className = "message " + type;
    div.textContent = message;

    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}


async function loadHistory() {
    try {
        const response = await fetch("/history");

        if (!response.ok) {
            throw new Error("Could not load chat history");
        }

        const history = await response.json();
        const chatBox = document.getElementById("chat-box");

        chatBox.innerHTML = "";

        history.reverse().forEach(item => {
            addMessage(item.question, "user");
            addMessage(item.answer, "bot");
        });

    } catch (error) {
        alert(error.message);
    }
}


async function predictFlower() {
    const result = document.getElementById("prediction-result");

    const values = {
        sepal_length: Number(document.getElementById("sl").value),
        sepal_width: Number(document.getElementById("sw").value),
        petal_length: Number(document.getElementById("pl").value),
        petal_width: Number(document.getElementById("pw").value)
    };

    if (Object.values(values).some(value => !Number.isFinite(value) || value <= 0)) {
        result.textContent = "Please enter all four measurements with valid positive values.";
        return;
    }

    result.textContent = "Predicting...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(values)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Prediction failed");
        }

        result.textContent =
            "Predicted Species: " + data.species +
            (data.confidence !== null
                ? " | Confidence: " + data.confidence + "%"
                : "");

    } catch (error) {
        result.textContent = "Error: " + error.message;
    }
}


document.getElementById("question").addEventListener("keydown", event => {
    if (event.key === "Enter") {
        sendMessage();
    }
});
