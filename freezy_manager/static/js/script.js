// 🔥 Confirmation avant suppression
document.querySelectorAll(".btn-danger").forEach(btn => {
    btn.addEventListener("click", function (e) {
        if (!confirm("Voulez-vous vraiment supprimer cet élément ?")) {
            e.preventDefault();
        }
    });
});

// 🔥 Message console
console.log("Freezy Manager chargé 🚀"); 

function showMessage(text) {
    const box = document.getElementById("message-box");
    box.innerHTML = `<div class="alert alert-success">${text}</div>`;
}

// Exemple
showMessage("Bienvenue dans Freezy Manager !");

document.querySelectorAll("button").forEach(btn => {
    btn.addEventListener("click", () => {
        btn.innerText = "Traitement...";
    });
}); 

window.onload = function() {
    let box = document.getElementById("message-box");

    if (box) {
        box.innerHTML = `
            <div class="alert alert-success">
                🚀 Bienvenue sur Freezy Manager
            </div>
        `;
    }
}