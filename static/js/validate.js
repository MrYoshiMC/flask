// validate.js - stopper skjemaet hvis et felt er tomt.
// Brukes både på login-siden og på siden for ny bruker.
const form = document.querySelector("form");

form.addEventListener("submit", function (event) {
    const username = document.getElementById("un").value.trim();
    const password = document.getElementById("pwd").value;

    if (username === "" || password === "") {
        event.preventDefault(); // ikke send skjemaet til serveren
        document.getElementById("error").textContent = "Fyll ut både brukernavn og passord";
    }
});
