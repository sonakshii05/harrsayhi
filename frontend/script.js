// ===============================
// ✨ SEND FUNCTION
// ===============================
async function send() {
  const output = document.getElementById("output");
  const button = document.querySelector("button");

  // Prevent empty submission
  const userText = document.getElementById("prompt").value.trim();
  if (!userText) {
    output.innerText = "⚠️ Please write something first.";
    return;
  }

  // Disable button while loading
  button.disabled = true;
  button.innerText = "Casting...";
  output.innerText = "✨ Thinking like a human...";

  const body = {
    prompt: userText,
    style: document.getElementById("style").value,
    type: document.getElementById("type").value,
    humanize: document.getElementById("humanize").checked,
    grammar: document.getElementById("grammar").checked,
    ai_soften: document.getElementById("ai_soften").checked,
    plagiarism: document.getElementById("plagiarism").checked
  };

  try {
    const res = await fetch("http://localhost:8000/generate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(body)
    });

    if (!res.ok) {
      throw new Error("Server error");
    }

    const data = await res.json();

    if (!data.output) {
      throw new Error("Invalid response format");
    }

    typeWriter(data.output, output, 15);

  } catch (error) {
    console.error(error);
    output.innerText = "⚠️ Something went wrong. Is your backend running?";
  } finally {
    button.disabled = false;
    button.innerText = "Cast Spell";
  }
}


// ===============================
// 🔥 TYPEWRITER EFFECT
// ===============================
function typeWriter(text, element, speed = 20) {
  element.innerHTML = "";
  let i = 0;

  function typing() {
    if (i < text.length) {
      element.innerHTML += text.charAt(i);
      i++;
      setTimeout(typing, speed);
    }
  }

  typing();
}


// ===============================
// ✨ SPARKLE GENERATOR
// ===============================
document.addEventListener("DOMContentLoaded", () => {
  const sparkleContainer = document.querySelector(".sparkles");

  if (!sparkleContainer) return;

  for (let i = 0; i < 60; i++) {
    const star = document.createElement("span");
    star.style.left = Math.random() * 100 + "vw";
    star.style.animationDuration = (3 + Math.random() * 5) + "s";
    star.style.animationDelay = Math.random() * 5 + "s";
    sparkleContainer.appendChild(star);
  }
});
