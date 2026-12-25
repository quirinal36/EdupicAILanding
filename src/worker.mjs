export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname !== "/api/reservations") {
      return env.ASSETS.fetch(request);
    }

    const reply = (message, status) => Response.json(
      { message }, { status, headers: { "Cache-Control": "no-store" } }
    );
    if (request.method !== "POST") {
      return new Response(null, { status: 405, headers: { Allow: "POST" } });
    }
    if (request.headers.get("Origin") !== url.origin ||
        !request.headers.get("Content-Type")?.startsWith("application/json")) {
      return reply("요청 형식이 올바르지 않습니다.", 400);
    }

    let fields;
    try {
      const reader = request.body.getReader();
      const decoder = new TextDecoder();
      let size = 0;
      let body = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        size += value.byteLength;
        if (size > 4096) {
          await reader.cancel();
          return reply("입력 내용이 너무 깁니다.", 413);
        }
        body += decoder.decode(value, { stream: true });
      }
      fields = JSON.parse(body + decoder.decode());
    } catch {
      return reply("입력 내용을 확인해 주세요.", 400);
    }

    const name = typeof fields?.name === "string" ? fields.name.trim() : "";
    const phone = typeof fields?.phone === "string" ? fields.phone.trim() : "";
    const email = typeof fields?.email === "string" ? fields.email.trim() : "";
    const digits = phone.replace(/\D/g, "");
    if (!name || name.length > 100 || phone.length > 32 ||
        !/^\+?[\d ()-]+$/.test(phone) || digits.length < 8 || digits.length > 15 ||
        email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) ||
        fields?.consent !== true) {
      return reply("이름, 전화번호, 이메일과 수집 동의를 확인해 주세요.", 400);
    }

    const key = env.SUPABASE_PUBLISHABLE_KEY?.trim();
    const base = env.SUPABASE_URL?.trim();
    const projectUrl = base && URL.canParse(base) ? new URL(base) : null;
    if (projectUrl?.protocol !== "https:" || !key?.startsWith("sb_publishable_")) {
      console.error("Reservation configuration unavailable", {
        url: !base ? "missing" : projectUrl?.protocol === "https:" ? "valid" : "invalid",
        publishableKey: !key ? "missing" : key.startsWith("sb_publishable_") ? "valid_format" : "invalid_format"
      });
      return reply("예약 접수 설정을 확인 중입니다. 잠시 후 다시 시도해 주세요.", 503);
    }

    try {
      const endpoint = new URL("/rest/v1/consultation_reservations", projectUrl);
      const result = await fetch(endpoint, {
        method: "POST",
        headers: { apikey: key, "Content-Type": "application/json", Prefer: "return=minimal" },
        body: JSON.stringify({ name, phone, email, consent: true }),
        signal: AbortSignal.timeout(10000)
      });
      if (!result.ok) {
        const error = await result.json().catch(() => null);
        const code = typeof error?.code === "string" && /^(?:[0-9A-Z]{5}|PGRST[0-9]{3})$/.test(error.code)
          ? error.code
          : undefined;
        console.error("Supabase reservation insert failed", { status: result.status, code });
        return reply("접수하지 못했습니다. 잠시 후 다시 시도해 주세요.", 503);
      }
      return reply("상담 요청이 접수되었습니다. 남겨주신 연락처로 안내드리겠습니다.", 201);
    } catch {
      console.error("Supabase reservation request failed before a response was received");
      return reply("접수 결과를 확인할 수 없습니다. 잠시 후 다시 확인해 주세요.", 503);
    }
  }
};
