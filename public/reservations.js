const form = document.querySelector("#reservation-form");
const button = form.querySelector("button");
const status = document.querySelector("#reservation-status");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (button.disabled || !form.reportValidity()) return;

  const fields = new FormData(form);
  button.disabled = true;
  status.textContent = "상담 요청을 보내는 중입니다.";
  try {
    const response = await fetch("/api/reservations", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: fields.get("name"),
        phone: fields.get("phone"),
        email: fields.get("email"),
        consent: fields.has("consent")
      }),
      signal: AbortSignal.timeout(15000)
    });
    const result = await response.json();
    status.textContent = result.message;
    if (response.status === 201) form.reset();
  } catch {
    status.textContent = "접수 결과를 확인할 수 없습니다. 연결 상태를 확인해 주세요.";
  } finally {
    button.disabled = false;
  }
});
