const toggle = document.querySelector(".menu-toggle");
const links = document.querySelector(".nav-links");
if (toggle && links) {
  toggle.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));
  });
  links.querySelectorAll("a").forEach(a => a.addEventListener("click", () => links.classList.remove("open")));
}
const chatForm = document.querySelector("#chat-form");
if (chatForm) {
  const log = document.querySelector("#chat-log");
  const input = document.querySelector("#chat-input");
  chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const message = input.value.trim();
    if (!message) return;
    const user = document.createElement("p"); user.className = "user-message"; user.textContent = message; log.append(user);
    input.value = "";
    const waiting = document.createElement("p"); waiting.className = "bot-message"; waiting.textContent = "Thinking…"; log.append(waiting);
    try {
      const response = await fetch("/api/chat", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({message})});
      const data = await response.json();
      waiting.textContent = data.answer || "Sorry, no answer is available.";
    } catch { waiting.textContent = "The assistant is temporarily unavailable."; }
    log.scrollTop = log.scrollHeight;
  });
}
