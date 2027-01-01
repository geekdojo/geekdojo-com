// Keep the prompt readable and selectable without JavaScript or clipboard access.
((document, navigator, window) => {
  let clearCopyFeedback;
  for (const button of document.querySelectorAll(".ai-start [data-copy], .lesson-prompt [data-copy]")) {
    const source = document.getElementById(button.dataset.copy);
    const status = button.closest("section, li, .lesson-prompt").querySelector(".copy-result");
    const label = button.textContent;
    button.hidden = false;
    button.addEventListener("click", async () => {
      // Only the latest click may update either button or the text selection.
      clearCopyFeedback?.();
      const reset = () => {
        button.textContent = label;
        status.textContent = "";
        status.classList.remove("copy-success");
      };
      clearCopyFeedback = reset;
      try {
        await navigator.clipboard.writeText(source.textContent);
        if (clearCopyFeedback !== reset) return;
        button.textContent = "Copied";
        status.textContent = "Copied to clipboard.";
        status.classList.add("copy-success");
      } catch {
        if (clearCopyFeedback !== reset) return;
        const selection = window.getSelection();
        if (!selection) {
          status.textContent = "Select the text and use your device’s Copy command.";
          return;
        }
        const range = document.createRange();
        range.selectNodeContents(source);
        selection.removeAllRanges();
        selection.addRange(range);
        status.textContent = "Text selected. Use your device’s Copy command.";
      }
    });
  }
})(document, navigator, window);
