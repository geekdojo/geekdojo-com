// Keep the prompt readable and selectable without JavaScript or clipboard access.
for (const button of document.querySelectorAll(".ai-start [data-copy]")) {
  const source = document.getElementById(button.dataset.copy);
  const status = button.closest("li").querySelector(".copy-result");
  const label = button.textContent;
  let reset;
  button.hidden = false;
  button.addEventListener("click", async () => {
    clearTimeout(reset);
    try {
      await navigator.clipboard.writeText(source.textContent);
      button.textContent = "Copied";
      status.textContent = "Copied to clipboard.";
      status.classList.add("copy-success");
    } catch {
      const range = document.createRange();
      range.selectNodeContents(source);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.classList.remove("copy-success");
      status.textContent = "Text selected. Use your device’s Copy command.";
    }
    reset = setTimeout(() => {
      button.textContent = label;
      status.textContent = "";
    }, 3500);
  });
}
