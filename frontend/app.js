async function send() {

    const input = document.getElementById("input").value;

    const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: input
        })
    });

    const data = await response.json();

    document.getElementById("chat").innerHTML +=
        "<div>" + data.response + "</div>";
}
