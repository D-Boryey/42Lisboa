const baloon = document.querySelector("div");
const colors = ["red", "green", "blue"];
const originalSize = 200;
let size = originalSize;
let colorIndex = 0;

baloon.addEventListener("click", () => {
  size += 10;
  if (size > 420) {
    size = originalSize;
  }
  colorIndex = (colorIndex + 1) % colors.length;
  update_baloon();
});

baloon.addEventListener("mouseleave", () => {
  size = Math.max(originalSize, size - 5);
  colorIndex = (colorIndex - 1 + colors.length) % colors.length;
  update_baloon();
});

function update_baloon() {
  baloon.style.width = `${size}px`;
  baloon.style.height = `${size}px`;
  baloon.style.backgroundColor = colors[colorIndex];
}
