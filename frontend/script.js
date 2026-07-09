
const form = document.getElementById("safeForm");
const resultBox = document.getElementById("result");

form.addEventListener("submit", async function (e) {
  e.preventDefault();

  const combination = document.getElementById("combination").value;

  resultBox.innerHTML = "cracking safe: ";

  try {
    const res = await fetch("http://127.0.0.1:5000/api/crack_safe/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        actual_combination: combination
      })
    });

    const data = await res.json();

    if (res.ok) {
      resultBox.innerHTML =
    "<p><b>Cracked combination:</b> " + data.cracked_combination + "</p>" +
    "<p><b>Attempts:</b> " + data.attempts + "</p>";
    } else {
      resultBox.innerHTML = data.error;
    }

  } catch (err) {
    resultBox.innerHTML = "Backend is not running";
  }
});