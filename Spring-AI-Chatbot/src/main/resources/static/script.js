
// ==========================================
// 1. Get HTML Elements
// ==========================================

const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const chatMessages = document.getElementById("chatMessages");
const typingIndicator = document.getElementById("typingIndicator");
const sendButton = document.getElementById("sendButton");


// ==========================================
// 2. Generate or Retrieve Conversation ID
// ==========================================

let conversationId = sessionStorage.getItem("conversationId");

if (!conversationId) {

    conversationId = crypto.randomUUID();

    sessionStorage.setItem(
        "conversationId",
        conversationId
    );

}

console.log("Conversation ID:", conversationId);


// ==========================================
// 3. Add Message to Chat Window
// ==========================================

function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add(
        "message",
        sender + "-message"
    );

    // Add AI avatar for bot messages
    if (sender === "bot") {

        const avatar = document.createElement("div");

        avatar.classList.add("message-avatar");

        avatar.textContent = "AI";

        messageDiv.appendChild(avatar);

    }

    // Create message content
    const contentDiv = document.createElement("div");

    contentDiv.classList.add("message-content");

    // Safely display message as text
    contentDiv.textContent = message;

    messageDiv.appendChild(contentDiv);

    // Add message to chat window
    chatMessages.appendChild(messageDiv);

    // Scroll to latest message
    chatMessages.scrollTop = chatMessages.scrollHeight;

}


// ==========================================
// 4. Handle Chat Form Submission
// ==========================================

chatForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const message = userInput.value.trim();

    // Ignore empty messages
    if (!message) {
        return;
    }

    // Display user's message
    addMessage(message, "user");

    // Clear input field
    userInput.value = "";

    // Show typing indicator
    typingIndicator.classList.add("active");

    // Disable send button
    sendButton.disabled = true;

    try {

        // ==================================
        // 5. Call Spring Boot REST API
        // ==================================

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                message: message,

                // Send the same ID for this conversation
                conversationId: conversationId

            })

        });


        // ==================================
        // 6. Handle API Response
        // ==================================

        if (!response.ok) {

            const errorDetails = await response.text();

            console.error("Backend Error:", {
                status: response.status,
                details: errorDetails
            });

            throw new Error(
                "Unable to get AI response. HTTP " + response.status
            );

        }

        const data = await response.json();

        // Check whether AI response exists
        if (typeof data.response !== "string") {

            throw new Error("Invalid response received from server");

        }

        // Display AI response
        addMessage(data.response, "bot");


    } catch (error) {

        // ==================================
        // 7. Handle Errors
        // ==================================

        console.error("Chat API Error:", error);

        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );


    } finally {

        // ==================================
        // 8. Reset Chat Interface
        // ==================================

        // Hide typing indicator
        typingIndicator.classList.remove("active");

        // Enable send button
        sendButton.disabled = false;

        // Focus input field
        userInput.focus();

    }

});


// ==========================================
// 9. Focus Input When Page Loads
// ==========================================

userInput.focus();
