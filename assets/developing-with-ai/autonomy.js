// A shared link can select a starting example. The radios work without this script.
const requestedLevel = new URLSearchParams(location.search).get("autonomy")?.toLowerCase();
if (requestedLevel) {
  for (const option of document.querySelectorAll('.autonomy-picker input[name="autonomy"]')) {
    if (option.value.toLowerCase() === requestedLevel) {
      option.checked = true;
      break;
    }
  }
}
