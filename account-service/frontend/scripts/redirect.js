// Kullanıcı login olmuş mu?
const user = JSON.parse(localStorage.getItem("currentUser"));

if (!user) {
    window.location.href = "login.html";
}

document.getElementById("welcomeText").innerText =
    `Hello ${user.name}, welcome!`;

document.getElementById("goProducts").addEventListener("click", () => {
    window.location.href = "http://localhost:8002/products";
});
