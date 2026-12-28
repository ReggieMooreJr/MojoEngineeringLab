"use strict";
const filter = document.querySelector("#filter");
const cards = [...document.querySelectorAll("#modules article")];
const count = document.querySelector("#count");
function applyFilter() {
  let visible = 0;
  for (const card of cards) {
    card.hidden = filter.value !== "all" && filter.value !== card.dataset.status;
    if (!card.hidden) visible++;
  }
  count.textContent = visible + " capabilities shown";
}
filter.addEventListener("change", applyFilter);
applyFilter();
