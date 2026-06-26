async function sendMessage() {

    let input = document.getElementById("user-input");
    let message = input.value.trim();

    if(message === "")
        return;

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `
        <div class="message user">
            ${message}
        </div>
    `;

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;

    chatBox.innerHTML += `
        <div class="message bot" id="typing">
            Typing...
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

    let response = await fetch("/chat", {
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            message:message
        })
    });

    let data = await response.json();

    document.getElementById("typing").remove();

    chatBox.innerHTML += `
        <div class="message bot">
            ${data.response}
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;
}

document.getElementById("user-input")
.addEventListener("keypress", function(event){

    if(event.key === "Enter"){
        sendMessage();
    }

});