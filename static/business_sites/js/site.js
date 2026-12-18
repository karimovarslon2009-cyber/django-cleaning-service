(() => {
  const range = document.querySelector("[data-ba]");
  range?.addEventListener("input", () => range.closest(".ba").style.setProperty("--p", `${range.value}%`));
  const form = document.querySelector("[data-calc]");
  if (!form) return;
  const money = (n) => `${Math.round(n / 1000) * 1000}`.replace(/\B(?=(\d{3})+(?!\d))/g, " ") + " so‘m";
  const update = () => {
    const type = form.querySelector("[name=property_type]:checked");
    const rooms = Number(form.rooms.value);
    const extra = form.querySelector("[data-add]").checked ? 160000 : 0;
    form.querySelector("[data-rooms-out]").textContent = rooms;
    form.querySelector("[data-total]").textContent = money(Number(type.dataset.base) + (rooms - 1) * Number(type.dataset.room) + extra);
  };
  form.addEventListener("input", update);
  update();
})();
