const view = document.querySelector(".view");
const slider = view.querySelector("input");
const divider = view.querySelector(".divider");
const left = view.querySelector(".left");
const right = view.querySelector(".right");
const presets = document.querySelector('[role="group"]');

function update() {
  const cut = slider.valueAsNumber;
  view.style.setProperty("--cut", cut + "%");
  slider.setAttribute("aria-valuetext", cut + "% direct, " + (100 - cut) + "% bounced");
  divider.hidden = cut === 0 || cut === 100;
  for (const button of presets.children) {
    button.setAttribute("aria-pressed", button.value === slider.value);
  }

  // Never let a caption cross the divider, including after a resize.
  const width = view.clientWidth;
  for (const [label, share] of [[left, cut], [right, 100 - cut]]) {
    label.style.visibility = label.offsetWidth + 4 <= width * (share - 3) / 100 ? "visible" : "hidden";
  }
}

for (const button of presets.children) {
  button.addEventListener("click", () => {
    slider.value = button.value;
    update();
  });
}
slider.addEventListener("input", update);
presets.hidden = slider.hidden = false;
new ResizeObserver(update).observe(view);
update();
