async function sendMessage() {

    const input = document.getElementById("user-input");

    const message = input.value;

    if(message.trim() === ""){
        return;
    }

    const chatBox = document.getElementById("chat-box");

    // USER MESSAGE

    const userDiv = document.createElement("div");

    userDiv.className = "user-message";

    userDiv.innerText = message;

    chatBox.appendChild(userDiv);

    // CLEAR INPUT

    input.value = "";

    // BOT THINKING

    const botDiv = document.createElement("div");

    botDiv.className = "bot-message";

    botDiv.innerText = "Thinking...";

    chatBox.appendChild(botDiv);

    chatBox.scrollTop = chatBox.scrollHeight;

    // SEND TO FLASK

    const response = await fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    });

    const data = await response.json();

    botDiv.innerText = data.answer;

    chatBox.scrollTop = chatBox.scrollHeight;
}