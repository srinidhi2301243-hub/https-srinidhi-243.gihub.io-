const sendBtn = document.querySelector(".send-btn");
const messageInput = document.querySelector(".message-box input");
const messagesDiv = document.querySelector(".messages");

sendBtn.addEventListener("click", sendMessage);

messageInput.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

function sendMessage() {

    let message = messageInput.value.trim();

    if (message === "") {
        return;
    }

    let newMessage = document.createElement("div");

    newMessage.classList.add("message", "sent");

    let now = new Date();

    let time =
        now.getHours() + ":" +
        String(now.getMinutes()).padStart(2, "0");

    newMessage.innerHTML = `
        ${message}
        <span>${time}</span>
    `;

    messagesDiv.appendChild(newMessage);

    messagesDiv.scrollTop = messagesDiv.scrollHeight;

    setTimeout(() => {

    let reply = "";

    if (message.toLowerCase().includes("hello")) {
        reply = "Hi! How are you? 😊";
    }

    else if (message.toLowerCase().includes("how are you")) {
        reply = "I'm doing great! Thanks for asking 😄";
    }

    else if (message.toLowerCase().includes("bye")) {
        reply = "Goodbye! Have a nice day 👋";
    }

    else if (message.toLowerCase().includes("thank")) {
        reply = "You're welcome 😊";
    }

    else {
        reply = "Interesting! Tell me more 🤔";
    }

    receiveMessage(reply);

}, 1000);

    messageInput.value = "";
}

function receiveMessage(replyText) {

    let reply = document.createElement("div");

    reply.classList.add("message", "received");

    let now = new Date();

    let time =
        now.getHours() + ":" +
        String(now.getMinutes()).padStart(2, "0");

    reply.innerHTML = `
        ${replyText}
        <span>${time}</span>
    `;

    messagesDiv.appendChild(reply);

    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function toggleDarkMode() {

    document.body.classList.toggle("dark-mode");
}