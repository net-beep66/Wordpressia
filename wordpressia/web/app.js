async function sendMessage() {
    const prompt = document.getElementById("prompt").value;
    const fileInput = document.getElementById("fileInput").files[0];
    const messages = document.getElementById("messages");

    messages.innerHTML += `<p><strong>Toi :</strong> ${prompt}</p>`;

    let response;

    if (fileInput) {
        // Envoi d’un fichier
        const formData = new FormData();
        formData.append("file", fileInput);
        formData.append("prompt", prompt);

        response = await fetch("http://127.0.0.1:8000/query-file", {
            method: "POST",
            body: formData
        });
    } else {
        // Envoi texte simple
        response = await fetch("http://127.0.0.1:8000/query", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt })
        });
    }

    const data = await response.json();

    messages.innerHTML += `<p><strong>IA :</strong> ${JSON.stringify(data)}</p>`;
}
