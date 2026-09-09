(() => {
  "use strict";
  const STORE = "tl_reading_v2";
  const LEGACY_STORE = "tl_pucp_v1";
  const DAY = 86400000;
  const REVIEW_GAPS = [3, 7, 21];
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const byId = new Map(BANK.map(item => [item.id, item]));
  const htmlEscape = value => String(value ?? "").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"})[char]);
  const now = () => Date.now();
  const isoDay = time => { const date = new Date(time); return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2,"0")}-${String(date.getDate()).padStart(2,"0")}`; };
  const dateText = time => new Intl.DateTimeFormat("es-PE", {dateStyle:"medium", timeStyle:"short"}).format(new Date(time));
  const pct = (n, total) => total ? `${Math.round(n / total * 100)}%` : "—";
  const DISPLAY_LABELS = {
    "Ciudadania":"Ciudadanía", "Tecnologia":"Tecnología", "Educacion":"Educación", "Economia":"Economía", "Etica":"Ética",
    "Sintesis argumentativa":"Síntesis argumentativa", "Parafrasis":"Paráfrasis", "Debilitamiento o refutacion":"Debilitamiento o refutación",
    "Tono e intencion":"Tono e intención", "Titulo o subtitulo":"Título o subtítulo", "Situacion analoga":"Situación análoga", "Analisis visual":"Análisis visual"
  };
  const TIP_CATALOG = [
    {id:"first-task", moment:"home", skill:"*", trap:"", condition:ctx => ctx.historyLength === 0, priority:120, cooldown:3, title:"Nombra la tarea antes de leer", text:"Mira la pregunta y di en voz baja la acción exacta: inferir, sintetizar, comparar o evaluar."},
    {id:"scan-anchor", moment:"home", skill:"*", trap:"", condition:ctx => ctx.historyLength > 0, priority:48, cooldown:3, title:"Marca una palabra ancla", text:"Elige una palabra de la pregunta y búscala en el texto; empieza allí tu comprobación."},
    {id:"two-pass", moment:"home", skill:"*", trap:"", condition:() => true, priority:42, cooldown:3, title:"Usa dos pasadas", text:"Primera pasada: estructura. Segunda pasada: solo la evidencia que decide entre dos alternativas."},
    {id:"option-contrast", moment:"home", skill:"*", trap:"", condition:() => true, priority:38, cooldown:3, title:"Contrasta antes de elegir", text:"Reduce a dos opciones y señala una palabra que vuelva incompatible a cada distractor."},
    {id:"due-first", moment:"home", skill:"*", trap:"", condition:ctx => ctx.dueCount > 0, priority:90, cooldown:3, title:"Recupera antes de sumar", text:"Resuelve primero el repaso pendiente sin mirar notas; luego explica qué evidencia cambió tu decisión."},
    {id:"repeat-error", moment:"feedback", skill:"*", trap:"", condition:ctx => !ctx.response.correct && ctx.skillErrors >= 2, priority:130, cooldown:3, title:"Corta el error repetido", text:"Antes del siguiente caso, escribe mentalmente la regla en siete palabras y aplícala a una frase del texto."},
    {id:"wrong-evidence", moment:"feedback", skill:"*", trap:"", condition:ctx => !ctx.response.correct, priority:105, cooldown:3, title:"Vuelve a la línea decisiva", text:"Señala la frase que invalida tu elección y compara únicamente esa frase con la alternativa correcta."},
    {id:"late-correct", moment:"feedback", skill:"*", trap:"", condition:ctx => ctx.response.correct && !ctx.response.withinTime, priority:110, cooldown:3, title:"Recorta una relectura", text:"En el caso espejo, vuelve al texto una sola vez y busca únicamente la palabra ancla de la pregunta."},
    {id:"infer-boundary", moment:"feedback", skill:"Inferencia", trap:"", condition:ctx => !ctx.response.correct, priority:118, cooldown:3, title:"Separa indicio de conclusión", text:"Completa: “el texto dice…” y “por eso puedo concluir…”. Si agregas un dato nuevo, descártalo."},
    {id:"absolute-trap", moment:"feedback", skill:"*", trap:"absol", condition:ctx => !ctx.response.correct, priority:122, cooldown:3, title:"Audita las palabras extremas", text:"Subraya “siempre”, “nunca” o “todos” y exige una evidencia igual de absoluta antes de aceptarla."},
    {id:"summary-focus", moment:"summary", skill:"*", trap:"", condition:ctx => Boolean(ctx.weak), priority:100, cooldown:3, title:"Una habilidad, tres comprobaciones", text:ctx => `Selecciona ${pretty(ctx.weak)} y resuelve tres casos seguidos explicando la evidencia antes de marcar.`},
    {id:"summary-anchor", moment:"summary", skill:"*", trap:"", condition:ctx => Boolean(ctx.weak), priority:92, cooldown:3, title:"Lleva una palabra ancla", text:ctx => `En el próximo caso de ${pretty(ctx.weak)}, identifica una palabra ancla y vuelve al texto una sola vez.`},
    {id:"summary-explain", moment:"summary", skill:"*", trap:"", condition:ctx => Boolean(ctx.weak), priority:84, cooldown:3, title:"Explica antes de marcar", text:"En los próximos tres casos, formula una razón breve y señala la frase que la respalda antes de elegir."},
    {id:"summary-variety", moment:"summary", skill:"*", trap:"", condition:ctx => !ctx.weak, priority:60, cooldown:3, title:"Conserva la variedad", text:"Inicia una misión nueva y mantén la regla: una evidencia concreta antes de cada elección."},
    {id:"summary-transfer", moment:"summary", skill:"*", trap:"", condition:ctx => !ctx.weak, priority:55, cooldown:3, title:"Cambia de tema, conserva el método", text:"Elige un tema distinto y repite la misma secuencia: tarea, palabra ancla, evidencia y descarte."},
    {id:"summary-review", moment:"summary", skill:"*", trap:"", condition:ctx => !ctx.weak, priority:50, cooldown:3, title:"Cierra con recuperación", text:"Sin volver al texto, resume una idea central y una trampa que descartaste durante esta sesión."},
  ];
  const pretty = value => DISPLAY_LABELS[value] || value;
  const median = values => { const sorted = [...values].sort((a,b) => a-b); if (!sorted.length) return null; const middle = Math.floor(sorted.length / 2); return sorted.length % 2 ? sorted[middle] : Math.round((sorted[middle - 1] + sorted[middle]) / 2); };
  const formatTime = seconds => `${String(Math.floor(Math.abs(seconds) / 60)).padStart(2,"0")}:${String(Math.abs(seconds) % 60).padStart(2,"0")}`;
  const announce = message => { $("#announcer").textContent = ""; requestAnimationFrame(() => $("#announcer").textContent = message); };
  const seedFrom = text => { let h = 2166136261; for (let i=0; i<text.length; i++) { h ^= text.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
  const rngFrom = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const blankState = () => ({version:2, accessed:false, migrated:false, history:[], sessions:[], recentIds:[], reviews:{}, seen:{}, activeSession:null, prefs:{navOpen:true, mapOpen:true, tipHistory:[], tipSlots:{}}, lastSavedAt:null});

  let state = blankState();
  let active = null;
  let tickId = null;
  let lastFocus = null;
  let confirmAction = null;
  let confirmReturnFocus = null;
  let homeTipDeck = [];
  let homeTipIndex = 0;

  function migrateLegacy(base) {
    if (base.migrated) return base;
    try {
      const legacy = JSON.parse(localStorage.getItem(LEGACY_STORE) || "null");
      if (legacy && legacy.ans && typeof legacy.ans === "object") {
        Object.entries(legacy.ans).forEach(([key, answer]) => {
          const numeric = Number(key);
          const exercise = BANK[numeric - 1];
          if (!exercise || base.seen[exercise.id]) return;
          const at = now() - DAY;
          base.seen[exercise.id] = {count:1, correct:answer.ok ? 1 : 0, lastAt:at};
          base.history.push({id:`legacy-${exercise.id}`, sessionId:"legacy", mode:"Migrado", exerciseId:exercise.id, optionId:exercise.options[answer.pick]?.id || "", correct:Boolean(answer.ok), seconds:Number(answer.secs) || exercise.target_seconds, withinTime:Boolean(answer.ok) && Number(answer.secs) <= exercise.target_seconds, at, migrated:true, firstSeen:true});
        });
      }
    } catch (_) { /* A corrupt legacy value must never block the new app. */ }
    base.migrated = true;
    return base;
  }

  function restore() {
    let parsed = blankState();
    try { parsed = {...parsed, ...JSON.parse(localStorage.getItem(STORE) || "{}")}; }
    catch (_) { parsed = blankState(); }
    parsed.history = Array.isArray(parsed.history) ? parsed.history : [];
    parsed.sessions = Array.isArray(parsed.sessions) ? parsed.sessions : [];
    parsed.recentIds = Array.isArray(parsed.recentIds) ? parsed.recentIds.slice(-30) : [];
    parsed.reviews = parsed.reviews && typeof parsed.reviews === "object" ? parsed.reviews : {};
    parsed.seen = parsed.seen && typeof parsed.seen === "object" ? parsed.seen : {};
    parsed.prefs = {...blankState().prefs, ...(parsed.prefs || {})};
    parsed.prefs.tipHistory = Array.isArray(parsed.prefs.tipHistory) ? parsed.prefs.tipHistory.slice(-60) : [];
    parsed.prefs.tipSlots = parsed.prefs.tipSlots && typeof parsed.prefs.tipSlots === "object" ? parsed.prefs.tipSlots : {};
    return migrateLegacy(parsed);
  }

  function save() {
    state.lastSavedAt = now();
    try {
      localStorage.setItem(STORE, JSON.stringify(state));
      $("#saveState").textContent = "Guardado ahora";
      window.setTimeout(() => $("#saveState").textContent = "Guardado local", 1200);
    } catch (_) {
      $("#saveState").textContent = "No se pudo guardar";
      announce("No se pudo guardar el avance. Revisa el espacio disponible del navegador.");
    }
  }

  function validateRuntimeBank() {
    if (!Array.isArray(BANK) || BANK.length < 300) throw new Error("El banco no está completo.");
    if (byId.size !== BANK.length) throw new Error("El banco contiene identificadores repetidos.");
    BANK.forEach(item => { if (!Array.isArray(item.options) || item.options.length !== 4) throw new Error(`El ejercicio ${item.id} está incompleto.`); });
  }

  function tipContextKey(moment, suffix = "") {
    return `${moment}-${state.sessions.length}-${suffix || "default"}`;
  }

  function eligibleTips(moment, context, includeCachedId = "") {
    const ordinal = state.sessions.length;
    const recentIds = new Set(state.prefs.tipHistory.filter(entry => ordinal - Number(entry.sessionOrdinal || 0) < 3).map(entry => entry.id));
    return TIP_CATALOG.filter(tip => tip.moment === moment)
      .filter(tip => tip.skill === "*" || tip.skill === context.skill)
      .filter(tip => !tip.trap || String(context.trap || "").toLowerCase().includes(tip.trap))
      .filter(tip => tip.condition(context))
      .filter(tip => tip.id === includeCachedId || !recentIds.has(tip.id))
      .sort((a,b) => b.priority - a.priority || a.id.localeCompare(b.id));
  }

  function rememberTip(tip, moment, slot) {
    if (!tip) return;
    state.prefs.tipSlots[slot] = tip.id;
    if (!state.prefs.tipHistory.some(entry => entry.slot === slot && entry.id === tip.id)) {
      state.prefs.tipHistory.push({id:tip.id, moment, slot, sessionOrdinal:state.sessions.length, at:now(), cooldown:tip.cooldown});
      state.prefs.tipHistory = state.prefs.tipHistory.slice(-60);
    }
    save();
  }

  function chooseTip(moment, context, slot) {
    const cachedId = state.prefs.tipSlots[slot];
    const cached = TIP_CATALOG.find(tip => tip.id === cachedId && tip.moment === moment && tip.condition(context));
    if (cached) return cached;
    const choice = eligibleTips(moment, context)[0] || null;
    rememberTip(choice, moment, slot);
    return choice;
  }

  function tipText(tip, context) { return typeof tip.text === "function" ? tip.text(context) : tip.text; }

  function renderHomeTip() {
    if (!$("#homeTipTitle")) return;
    const context = {historyLength:state.history.length, dueCount:dueReviews().length};
    const slot = tipContextKey("home");
    const selected = chooseTip("home", context, slot);
    const candidates = eligibleTips("home", context, selected?.id);
    homeTipDeck = [selected, ...candidates.filter(tip => tip.id !== selected?.id)].filter(Boolean).slice(0, 3);
    if (!homeTipDeck.length) return;
    homeTipIndex = Math.max(0, homeTipDeck.findIndex(tip => tip.id === state.prefs.tipSlots[slot]));
    paintHomeTip(false);
  }

  function paintHomeTip(announceChange = true) {
    const tip = homeTipDeck[homeTipIndex]; if (!tip) return;
    $("#homeTipTitle").textContent = tip.title;
    $("#homeTipText").textContent = tipText(tip, {historyLength:state.history.length, dueCount:dueReviews().length});
    $("#tipContext").textContent = state.history.length ? "Para tu siguiente misión" : "Para tu primera misión";
    $("#tipPosition").textContent = `${homeTipIndex + 1} de ${homeTipDeck.length}`;
    $("#tipPrev").disabled = homeTipDeck.length < 2;
    $("#tipNext").disabled = homeTipDeck.length < 2;
    if (announceChange) announce(`${tip.title}. ${tipText(tip, {})}`);
  }

  function cycleHomeTip(step) {
    if (homeTipDeck.length < 2) return;
    homeTipIndex = (homeTipIndex + step + homeTipDeck.length) % homeTipDeck.length;
    const tip = homeTipDeck[homeTipIndex];
    rememberTip(tip, "home", tipContextKey("home"));
    paintHomeTip(true);
  }

  function boot() {
    const bar = $("#loadBar");
    const text = $("#bootText");
    $("#retryBoot").classList.add("hidden");
    try {
      bar.style.width = "35%";
      validateRuntimeBank();
      bar.style.width = "68%";
      state = restore();
      bar.style.width = "100%";
      save();
      if (state.accessed) enterApp();
      else {
        text.textContent = `${BANK.length} ejercicios listos. Tu historial se guardará únicamente en este dispositivo.`;
        $("#accessBtn").classList.remove("hidden");
        $("#accessBtn").focus();
      }
    } catch (error) {
      text.textContent = `${error.message} Puedes reintentar sin perder tu progreso.`;
      bar.style.width = "0";
      $("#retryBoot").classList.remove("hidden");
    }
  }

  function enterApp() {
    state.accessed = true;
    save();
    $("#boot").classList.add("hidden");
    $("#app").classList.remove("hidden");
    setNav(Boolean(state.prefs.navOpen), false);
    populateFilters();
    refreshAll();
    showView("inicio", false);
    $("#main").focus();
  }

  function setNav(open, focus = true) {
    const app = $("#app");
    const mobile = matchMedia("(max-width: 980px)").matches;
    app.classList.toggle("nav-open", mobile && open);
    app.classList.toggle("nav-hidden", !mobile && !open);
    state.prefs.navOpen = open;
    $("#showNav").setAttribute("aria-expanded", String(open));
    save();
    if (focus) (open ? $("#hideNav") : $("#showNav")).focus();
  }

  function updateSessionMapControl(open) {
    const control = $("#toggleSessionMap");
    control.setAttribute("aria-expanded", String(open));
    control.setAttribute("aria-label", `${open ? "Cerrar" : "Abrir"} mapa de preguntas`);
    control.title = `${open ? "Cerrar" : "Abrir"} mapa de preguntas`;
    $("#sessionMap").setAttribute("aria-hidden", String(!open));
  }

  function isSessionMapOpen() {
    const workspace = $("#workspace");
    return matchMedia("(max-width: 980px)").matches
      ? workspace.classList.contains("map-open")
      : !workspace.classList.contains("map-hidden");
  }

  function setSessionMap(open, focus = true, persist = true) {
    const workspace = $("#workspace");
    const mobile = matchMedia("(max-width: 980px)").matches;
    workspace.classList.toggle("map-open", mobile && open);
    workspace.classList.toggle("map-hidden", !mobile && !open);
    if (persist) { state.prefs.mapOpen = open; save(); }
    updateSessionMapControl(open);
    if (focus) (open ? $("#closeSessionMap") : $("#toggleSessionMap")).focus();
  }

  function syncSessionMapForViewport() {
    const workspace = $("#workspace");
    const mobile = matchMedia("(max-width: 980px)").matches;
    if (mobile) {
      workspace.classList.remove("map-hidden");
      updateSessionMapControl(workspace.classList.contains("map-open"));
    } else {
      workspace.classList.remove("map-open");
      workspace.classList.toggle("map-hidden", state.prefs.mapOpen === false);
      updateSessionMapControl(state.prefs.mapOpen !== false);
    }
  }

  function showView(name, focus = true) {
    const target = $(`#view-${name}`) || $("#view-inicio");
    $$(".view").forEach(view => { view.classList.toggle("active", view === target); view.classList.remove("is-entering"); });
    requestAnimationFrame(() => target.classList.add("is-entering"));
    window.setTimeout(() => target.classList.remove("is-entering"), 220);
    $$("#nav [data-view]").forEach(button => button.setAttribute("aria-current", button.dataset.view === name ? "page" : "false"));
    $("#viewTitle").textContent = target.dataset.title;
    $("#viewEyebrow").textContent = target.dataset.eyebrow;
    history.replaceState(null, "", `#${name}`);
    if (matchMedia("(max-width: 980px)").matches) setNav(false, false);
    refreshAll();
    if (focus) $("#main").focus();
  }

  function attempts(limit = 50) { return state.history.filter(item => byId.has(item.exerciseId) && item.firstSeen).slice(-limit); }
  function weaknessBySkill() {
    const map = {};
    state.history.forEach(attempt => {
      const exercise = byId.get(attempt.exerciseId); if (!exercise) return;
      const row = map[exercise.skill] ||= {total:0, correct:0, timed:0};
      row.total++; row.correct += attempt.correct ? 1 : 0; row.timed += attempt.withinTime ? 1 : 0;
    });
    return map;
  }
  function dueReviews() { return Object.entries(state.reviews).filter(([id, review]) => byId.has(id) && review.stage < REVIEW_GAPS.length && review.dueAt <= now()).map(([id]) => id); }

  function refreshAll() {
    const recent = attempts();
    const correct = recent.filter(item => item.correct).length;
    const timed = recent.filter(item => item.withinTime).length;
    const middle = median(recent.filter(item => item.correct).map(item => item.seconds));
    const viewed = Object.keys(state.seen).filter(id => byId.has(id)).length;
    $("#metricAccuracy").textContent = pct(correct, recent.length);
    $("#metricMedian").textContent = middle === null ? "—" : `${middle}s`;
    $("#metricTimed").textContent = pct(timed, recent.length);
    $("#metricCoverage").textContent = pct(viewed, BANK.length).replace("—", "0%");
    $("#coverageDetail").textContent = `${viewed} de ${BANK.length}`;
    const due = dueReviews();
    $("#reviewCount").textContent = due.length;
    renderReview(due);
    renderHistory();
    renderSkills();
    renderStreak();
    renderRecommendation();
    renderHomeTip();
    updateFilterResult();
  }

  function renderStreak() {
    const days = [...new Set(state.history.map(item => isoDay(item.at)))].sort().reverse();
    let streak = 0;
    let cursor = new Date(); cursor.setHours(0,0,0,0);
    if (days[0] && days[0] !== isoDay(cursor.getTime())) cursor.setDate(cursor.getDate() - 1);
    while (days.includes(isoDay(cursor.getTime()))) { streak++; cursor.setDate(cursor.getDate() - 1); }
    $("#streak").textContent = `${streak} ${streak === 1 ? "día" : "días"}`;
    $("#lastPractice").textContent = days.length ? `Última práctica: ${new Intl.DateTimeFormat("es-PE", {dateStyle:"medium"}).format(new Date(state.history.at(-1).at))}` : "Empieza hoy";
  }

  function renderRecommendation() {
    const weak = Object.entries(weaknessBySkill()).filter(([,v]) => v.total >= 2).sort((a,b) => a[1].timed/a[1].total - b[1].timed/b[1].total)[0];
    const unseen = BANK.length - Object.keys(state.seen).length;
    $("#newEstimate").textContent = unseen ? `${Math.min(10, unseen)} inéditos disponibles` : "Mezcla adaptativa";
    if (state.activeSession) {
      $("#missionReason").textContent = "Tienes una sesión pausada. Retómala exactamente donde la dejaste.";
      $("#startMission").textContent = "Continuar sesión →";
    } else {
      $("#missionReason").textContent = weak ? `Prioriza ${pretty(weak[0])} y combina casos nuevos para evitar respuestas de memoria.` : "Combina casos inéditos y distintas habilidades para crear tu primera línea base.";
      $("#startMission").textContent = "Comenzar misión →";
    }
    if (weak) {
      $("#nextTitle").textContent = `Refuerza ${pretty(weak[0])}`;
      $("#nextText").textContent = `Solo ${pct(weak[1].timed, weak[1].total)} de tus respuestas fueron correctas dentro del tiempo.`;
    } else if (dueReviews().length) {
      $("#nextTitle").textContent = "Tienes repasos vencidos";
      $("#nextText").textContent = "Recuperarlos ahora fortalece la memoria antes de seguir sumando contenido.";
    }
  }

  function populateFilters() {
    const add = (selector, values) => { const select = $(selector); values.forEach(value => select.insertAdjacentHTML("beforeend", `<option value="${htmlEscape(value)}">${htmlEscape(pretty(value))}</option>`)); };
    add("#topicFilter", [...new Set(BANK.map(item => item.topic))].sort());
    add("#skillFilter", [...new Set(BANK.map(item => item.skill))].sort());
  }
  function filteredBank() {
    const topic = $("#topicFilter").value, skill = $("#skillFilter").value, stars = Number($("#starsFilter").value || 0);
    return BANK.filter(item => (!topic || item.topic === topic) && (!skill || item.skill === skill) && (!stars || item.stars === stars));
  }
  function updateFilterResult() {
    if (!$("#topicFilter")) return;
    const list = filteredBank();
    const unseen = list.filter(item => !state.seen[item.id]).length;
    $("#filterResult").textContent = list.length ? `${list.length} casos disponibles · ${unseen} inéditos. La sesión evitará tus últimos 30 casos mientras haya alternativas.` : "No hay casos con esta combinación. Cambia uno de los filtros para continuar.";
    $("#startFiltered").disabled = !list.length;
  }
  function renderSkills() {
    if (!$("#skillMap")) return;
    const weak = weaknessBySkill();
    $("#skillMap").innerHTML = [...new Set(BANK.map(item => item.skill))].sort().map(skill => {
      const total = BANK.filter(item => item.skill === skill).length;
      const row = weak[skill];
      const score = row ? pct(row.timed, row.total) : "Sin línea base";
      return `<div class="skill-row"><div><b>${htmlEscape(pretty(skill))}</b><small>${total} casos · correctas a tiempo</small></div><span>${score}</span></div>`;
    }).join("");
  }
  function renderReview(due) {
    const button = $("#startReview");
    button.disabled = !due.length;
    $("#reviewState").innerHTML = due.length ? `<p class="eyebrow">Listos para hoy</p><h2>${due.length} ${due.length === 1 ? "caso vencido" : "casos vencidos"}</h2><p>La sesión empezará por estos ejercicios y alternará habilidades para evitar automatismos.</p>` : `<p class="eyebrow">Nada vencido hoy</p><h2>Tu memoria está al día</h2><p>Los próximos repasos aparecerán aquí. Mientras tanto, una misión nueva aumenta tu cobertura.</p>`;
    $("#reviewList").innerHTML = due.slice(0, 12).map(id => { const item = byId.get(id); const review = state.reviews[id]; return `<div class="review-row"><div><b>${htmlEscape(pretty(item.skill))}</b><small>${htmlEscape(pretty(item.topic))} · nivel ${review.stage + 1} de 3</small></div><span class="stars" aria-label="Dificultad: ${item.stars} de 5 estrellas">${"★".repeat(item.stars)}${"☆".repeat(5-item.stars)}</span></div>`; }).join("");
  }
  function renderHistory() {
    const rows = [...state.history].reverse();
    $("#historyEmpty").classList.toggle("hidden", Boolean(rows.length));
    $("#historyContent").classList.toggle("hidden", !rows.length);
    $("#historyEmpty").innerHTML = `<p class="eyebrow">Aún sin intentos</p><h2>Tu historial empieza con una respuesta</h2><p>Completa una misión para ver precisión, ritmo y habilidades practicadas.</p>`;
    $("#historyRows").innerHTML = rows.map(attempt => { const item = byId.get(attempt.exerciseId); if (!item) return ""; return `<tr><td>${dateText(attempt.at)}</td><td>${htmlEscape(attempt.mode)}</td><td>${htmlEscape(item.id)}</td><td>${htmlEscape(pretty(item.skill))}</td><td class="${attempt.correct ? "result-ok" : "result-bad"}">${attempt.correct ? (attempt.withinTime ? "Correcta a tiempo" : "Correcta fuera de tiempo") : "Incorrecta"}</td><td>${attempt.seconds}s / ${item.target_seconds}s</td></tr>`; }).join("");
  }

  function makeSelection(pool, count, seed, mode) {
    const random = rngFrom(seed);
    const recent = new Set(state.recentIds.slice(-30));
    const due = new Set(dueReviews());
    const weakness = weaknessBySkill();
    const scored = pool.map(item => {
      const seen = state.seen[item.id];
      const weak = weakness[item.skill];
      const weakScore = weak && weak.total >= 2 ? (1 - weak.timed / weak.total) * 280 : 0;
      let score = !seen ? 1200 : 100;
      if (due.has(item.id)) score += 850;
      score += weakScore;
      const lastAttempt = [...state.history].reverse().find(attempt => attempt.exerciseId === item.id);
      if (lastAttempt?.correct && now() - lastAttempt.at < 14 * DAY && pool.some(candidate => !state.seen[candidate.id]) && !due.has(item.id)) score -= 2200;
      if (recent.has(item.id)) score -= mode === "simulation" ? 300 : 1600;
      return {item, score:score + random() * 90};
    }).sort((a,b) => b.score - a.score);
    const selected = [];
    while (selected.length < Math.min(count, pool.length)) {
      let index = scored.findIndex(candidate => {
        if (selected.some(item => item.id === candidate.item.id)) return false;
        const lastTwo = selected.slice(-2);
        const repeatedAxis = lastTwo.length === 2 && (lastTwo.every(item => item.skill === candidate.item.skill) || lastTwo.every(item => item.topic === candidate.item.topic));
        const repeatedPassage = mode !== "simulation" && selected.some(item => item.passage_id === candidate.item.passage_id);
        return !repeatedAxis && !repeatedPassage;
      });
      if (index < 0) index = scored.findIndex(candidate => !selected.some(item => item.id === candidate.item.id) && (mode === "simulation" || !selected.some(item => item.passage_id === candidate.item.passage_id)));
      if (index < 0) break;
      selected.push(scored.splice(index, 1)[0].item);
    }
    return selected;
  }

  function sessionSeed(mode) { return seedFrom(`${mode}|${isoDay(now())}|${state.sessions.length}|${state.history.length}`); }
  function startSession(mode, pool, count, label) {
    if (state.activeSession) {
      const paused = state.activeSession;
      openConfirm({
        eyebrow: "Sesión pausada",
        title: `¿Cambiar a ${label}?`,
        text: `Tienes ${paused.label} en la pregunta ${Math.min(paused.index + 1, paused.order.length)} de ${paused.order.length}. Para iniciar este modo se descartará únicamente esa sesión pausada; tu historial seguirá guardado.`,
        cancel: "Conservar sesión",
        accept: `Descartar e iniciar ${label}`,
        onAccept: () => { state.activeSession = null; active = null; save(); startSession(mode, pool, count, label); },
      });
      return;
    }
    const seed = sessionSeed(mode);
    const selection = makeSelection(pool, count, seed, mode);
    if (!selection.length) { announce("No hay ejercicios disponibles con esa selección."); return; }
    active = {id:`s-${now()}-${seed}`, mode, label, seed, order:selection.map(item => item.id), index:0, responses:{}, flags:[], startedAt:now(), currentStartedAt:now(), totalSeconds:selection.reduce((sum,item) => sum + item.target_seconds, 0), newAtStart:selection.filter(item => !state.seen[item.id]).length};
    state.activeSession = active;
    save();
    openWorkspace();
  }
  function restoreActive() {
    if (!state.activeSession || !Array.isArray(state.activeSession.order) || !state.activeSession.order.every(id => byId.has(id))) { state.activeSession = null; save(); startSession("daily", BANK, 10, "Misión diaria"); return; }
    active = state.activeSession;
    active.currentStartedAt = now();
    openWorkspace();
  }
  function openWorkspace() {
    lastFocus = document.activeElement;
    $("#workspace").classList.remove("hidden");
    $("#app").setAttribute("aria-hidden", "true");
    $("#app").inert = true;
    document.body.style.overflow = "hidden";
    setSessionMap(matchMedia("(max-width: 980px)").matches ? false : state.prefs.mapOpen !== false, false, false);
    renderExercise();
    stopTimer(); tickId = setInterval(tick, 250);
    $("#closeWorkspace").focus();
  }
  function currentExercise() { return byId.get(active.order[active.index]); }
  function renderVisual(visual) {
    if (!visual || typeof visual !== "object") return "";
    let labels = visual.labels || visual.categories || [];
    let values = visual.values || [];
    if ((!values.length || !labels.length) && Array.isArray(visual.data) && visual.data.length && typeof visual.data[0] === "object") {
      labels = visual.data.map(row => row.label ?? row.name ?? "Dato");
      values = visual.data.map(row => row.value ?? row.amount ?? 0);
    }
    if (!Array.isArray(values) || !values.length) return "";
    const max = Math.max(...values.map(Number), 1);
    const unit = visual.unit ? `<small>${htmlEscape(visual.unit)}</small>` : "";
    return `<figure class="visual-card" aria-label="${htmlEscape(`${visual.title || "Gráfico de datos"}${visual.unit ? `, unidad: ${visual.unit}` : ""}`)}"><h3>${htmlEscape(visual.title || "Gráfico de datos")} ${unit}</h3><div class="bars">${values.map((value,index) => `<div class="bar"><span>${htmlEscape(labels[index] || `Dato ${index+1}`)}</span><i style="width:${Math.max(5, Number(value)/max*100)}%"></i><b>${htmlEscape(value)}</b></div>`).join("")}</div></figure>`;
  }
  function visualOptions(item, sessionSeedValue = active?.seed || 0) {
    const options = [...item.options];
    const random = rngFrom(seedFrom(`${sessionSeedValue}|${item.id}|options`));
    for (let i = options.length - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1)); [options[i], options[j]] = [options[j], options[i]]; }
    return options;
  }
  function renderExercise() {
    const item = currentExercise(); if (!item) return;
    const response = active.responses[item.id];
    $("#sessionLabel").textContent = active.label;
    $("#exercisePosition").textContent = `${active.index + 1} / ${active.order.length}`;
    $("#progressBar").style.width = `${((active.index + (response ? 1 : 0)) / active.order.length) * 100}%`;
    $("#exerciseTopic").textContent = `Tema · ${pretty(item.topic)}`;
    $("#exerciseSkill").textContent = `Habilidad · ${pretty(item.skill)}`;
    const starText = `${"★".repeat(item.stars)}${"☆".repeat(5-item.stars)}`;
    $("#exerciseStars").textContent = starText;
    $("#exerciseStars").setAttribute("aria-label", `Dificultad: ${item.stars} de 5 estrellas`);
    $("#stimulus").innerHTML = `${item.text}${renderVisual(item.visual)}`;
    $("#exerciseTitle").textContent = item.question;
    $("#options").innerHTML = visualOptions(item).map((option,index) => `<button class="option" type="button" data-option="${htmlEscape(option.id)}"><span class="option-key">${"ABCD"[index]}</span><span>${htmlEscape(option.text)}</span></button>`).join("");
    $$(".option", $("#options")).forEach(button => button.addEventListener("click", () => answer(button.dataset.option)));
    $("#feedback").classList.add("hidden"); $("#feedback").classList.remove("revealed"); $("#feedback").innerHTML = "";
    const simulation = active.mode === "simulation";
    $("#globalTimer").classList.toggle("hidden", !simulation);
    $("#prevQuestion").classList.toggle("hidden", !simulation || active.index === 0);
    $("#flagQuestion").classList.toggle("hidden", !simulation);
    $("#flagQuestion").textContent = active.flags.includes(item.id) ? "Quitar marca" : "Marcar para revisar";
    $("#submitSimulation").classList.toggle("hidden", !simulation || active.index !== active.order.length - 1);
    $("#nextQuestion").classList.add("hidden");
    if (response) paintResponse(item, response, !simulation);
    active.currentStartedAt = response ? active.currentStartedAt : now();
    state.activeSession = active; save(); renderSessionMap(); tick();
    $("#workspace").scrollTop = 0;
  }
  function paintResponse(item, response, feedbackAllowed) {
    $$(".option", $("#options")).forEach(button => {
      button.classList.toggle("selected", button.dataset.option === response.optionId);
      if (feedbackAllowed) {
        button.disabled = true;
        button.classList.toggle("correct", button.dataset.option === item.correct_option_id);
        button.classList.toggle("incorrect", button.dataset.option === response.optionId && !response.correct);
      }
    });
    if (feedbackAllowed) renderFeedback(item, response);
  }
  function answer(optionId) {
    const item = currentExercise(); if (!item) return;
    if (active.mode !== "simulation" && active.responses[item.id]) return;
    const seconds = Math.max(1, Math.round((now() - active.currentStartedAt) / 1000));
    const response = {optionId, seconds, correct:optionId === item.correct_option_id, withinTime:optionId === item.correct_option_id && seconds <= item.target_seconds, at:now()};
    active.responses[item.id] = response;
    if (active.mode === "simulation") {
      paintResponse(item, response, false); renderSessionMap(); save();
      if (active.index < active.order.length - 1) { active.index++; active.currentStartedAt = now(); window.setTimeout(renderExercise, 80); }
      return;
    }
    recordAttempt(item, response);
    paintResponse(item, response, true);
    $("#nextQuestion").classList.remove("hidden");
    $("#nextQuestion").textContent = active.index === active.order.length - 1 ? "Ver resumen →" : "Siguiente →";
    state.activeSession = active; save(); renderSessionMap();
  }
  function recordAttempt(item, response) {
    const seenBefore = Boolean(state.seen[item.id]);
    state.history.push({id:`a-${active.id}-${item.id}`, sessionId:active.id, mode:active.label, exerciseId:item.id, ...response, firstSeen:!seenBefore});
    const seen = state.seen[item.id] ||= {count:0, correct:0, lastAt:0};
    seen.count++; seen.correct += response.correct ? 1 : 0; seen.lastAt = response.at;
    state.recentIds = [...state.recentIds.filter(id => id !== item.id), item.id].slice(-30);
    const review = state.reviews[item.id];
    if (!response.correct) state.reviews[item.id] = {stage:0, dueAt:response.at + REVIEW_GAPS[0] * DAY, lastWrongAt:response.at};
    else if (review && review.dueAt <= response.at) {
      review.stage++;
      review.dueAt = review.stage < REVIEW_GAPS.length ? response.at + REVIEW_GAPS[review.stage] * DAY : Number.MAX_SAFE_INTEGER;
    }
  }
  function renderFeedback(item, response) {
    const chosen = item.options.find(option => option.id === response.optionId);
    const correct = item.options.find(option => option.id === item.correct_option_id);
    const secondsLabel = `${response.seconds}s / objetivo ${item.target_seconds}s`;
    const title = response.correct ? (response.withinTime ? "Correcta y dentro del tiempo" : "Correcta, pero fuera del tiempo") : "La alternativa no se sostiene";
    const orderedOptions = visualOptions(item);
    const discards = orderedOptions.filter(option => option.id !== item.correct_option_id).map(option => `<div class="discard"><b>${"ABCD"[orderedOptions.indexOf(option)]}</b><span>${htmlEscape(option.explanation)}</span></div>`).join("");
    const diagnostic = response.correct ? correct.explanation : `${chosen?.explanation || "La alternativa no está respaldada."} Trampa detectada: ${chosen?.trap || item.trap}. ${item.trap}`;
    const problematic = !response.correct || !response.withinTime;
    const tipContext = {response, skill:item.skill, trap:chosen?.trap || item.trap, skillErrors:state.history.filter(attempt => byId.get(attempt.exerciseId)?.skill === item.skill && !attempt.correct).length};
    const coach = problematic ? chooseTip("feedback", tipContext, tipContextKey("feedback", `${active.id}-${item.id}`)) : null;
    const coachMarkup = coach ? `<aside class="coach-tip"><img src="assets/aecodito.webp" width="58" height="58" loading="lazy" decoding="async" alt=""><div><p class="eyebrow">Aecodito observa</p><h3>${htmlEscape(coach.title)}</h3><p>${htmlEscape(tipText(coach, tipContext))}</p></div></aside>` : "";
    $("#feedback").innerHTML = `<div class="verdict ${response.correct ? "good" : "bad"}"><span>${response.correct ? "✓" : "×"}</span><div><h2>${title}</h2><p>${secondsLabel}</p></div></div><div class="feedback-grid"><section class="feedback-block evidence"><h3>Evidencia</h3><p>${htmlEscape(item.evidence)}</p></section><section class="feedback-block diagnostic"><h3>Diagnóstico de la elección</h3><p>${htmlEscape(diagnostic)}</p></section><section class="feedback-block"><h3>Regla rápida</h3><p>${htmlEscape(item.rule)}</p></section></div><div class="mirror-action"><p><b>Caso parecido, texto distinto.</b><br>Aplica la misma regla en un tema diferente.</p><button class="button" id="mirrorBtn" type="button">Practicar caso espejo</button></div>${coachMarkup}<details class="feedback-more"><summary>Ver método y descarte de alternativas</summary><div class="feedback-more-grid"><section class="feedback-block"><h3>Método</h3><p>${htmlEscape(item.method)}</p></section><section class="feedback-block discard-list"><h3>Por qué se descartan</h3>${discards}</section></div></details>`;
    $("#feedback").classList.remove("hidden");
    $("#feedback").classList.add("revealed");
    window.setTimeout(() => $("#feedback").classList.remove("revealed"), 200);
    $("#mirrorBtn").addEventListener("click", () => startMirror(item));
    announce(title);
  }
  function findMirror(source) {
    const recent = new Set([...state.recentIds, ...active.order]);
    const sourceTags = new Set((source.mirror_tags || []).map(tag => tag.toLowerCase()));
    const candidates = BANK.filter(item => item.id !== source.id && item.topic !== source.topic && !recent.has(item.id)).map(item => ({item, score:(item.skill === source.skill ? 100 : 0) + (item.mirror_tags || []).filter(tag => sourceTags.has(tag.toLowerCase())).length * 20 + (!state.seen[item.id] ? 30 : 0)})).sort((a,b) => b.score - a.score);
    return (candidates[0] || {item:BANK.find(item => item.id !== source.id && item.topic !== source.topic)}).item;
  }
  function startMirror(source) {
    const mirror = findMirror(source); if (!mirror) return;
    active.order.splice(active.index + 1, 0, mirror.id);
    active.index++;
    active.currentStartedAt = now();
    state.activeSession = active;
    save();
    renderExercise();
    announce(`Caso espejo de ${pretty(source.skill)}, con un tema diferente.`);
  }
  function nextQuestion() {
    if (active.index >= active.order.length - 1) completeSession(true);
    else { active.index++; active.currentStartedAt = now(); renderExercise(); $("#exerciseTitle").focus({preventScroll:true}); }
  }
  function renderSessionMap() {
    $("#sessionDots").innerHTML = active.order.map((id,index) => `<button type="button" data-index="${index}" class="${active.responses[id] ? "done" : ""} ${active.flags.includes(id) ? "flag" : ""} ${index === active.index ? "current" : ""}" aria-label="Pregunta ${index+1}${active.responses[id] ? ", respondida" : ", pendiente"}${active.flags.includes(id) ? ", marcada" : ""}">${index+1}</button>`).join("");
    $$("#sessionDots button").forEach(button => button.addEventListener("click", () => { if (active.mode !== "simulation" && Number(button.dataset.index) > active.index) return; active.index = Number(button.dataset.index); renderExercise(); }));
  }
  function tick() {
    if (!active) return;
    const item = currentExercise();
    const elapsed = Math.max(0, Math.floor((now() - active.currentStartedAt) / 1000));
    const left = item.target_seconds - elapsed;
    const timer = $("#questionTimer");
    timer.querySelector("b").textContent = left >= 0 ? formatTime(left) : `+${formatTime(left)}`;
    timer.classList.toggle("warn", left >= 0 && left <= item.target_seconds * .25);
    timer.classList.toggle("over", left < 0);
    if (active.mode === "simulation") {
      const totalLeft = active.totalSeconds - Math.floor((now() - active.startedAt) / 1000);
      $("#globalTimer b").textContent = formatTime(totalLeft);
      $("#globalTimer").classList.toggle("over", totalLeft <= 0);
      if (totalLeft <= 0) completeSession(true);
    }
  }
  function stopTimer() { if (tickId) clearInterval(tickId); tickId = null; }

  function completeSession(showSummary) {
    if (!active) return;
    if (active.mode === "simulation") {
      active.order.forEach(id => { const response = active.responses[id]; if (response) recordAttempt(byId.get(id), response); });
    }
    const results = active.order.map(id => ({id, ...(active.responses[id] || {})})).filter(item => item.optionId);
    const sessionRecord = {id:active.id, mode:active.mode, label:active.label, seed:active.seed, order:active.order, responses:active.responses, startedAt:active.startedAt, completedAt:now(), resultCount:results.length};
    state.sessions.push(sessionRecord);
    state.activeSession = null;
    const finished = active;
    active = null;
    save(); closeWorkspace(false); refreshAll();
    if (showSummary) showSessionSummary(finished, results);
  }
  function showSessionSummary(session, results) {
    const correct = results.filter(item => item.correct).length;
    const timed = results.filter(item => item.withinTime).length;
    const med = median(results.filter(item => item.correct).map(item => item.seconds));
    const totalCount = session.mode === "simulation" ? session.order.length : results.length;
    const newCount = results.filter(item => state.history.find(attempt => attempt.sessionId === session.id && attempt.exerciseId === item.id)?.firstSeen).length;
    const weakCounts = {};
    results.filter(item => !item.withinTime).forEach(result => { const skill = byId.get(result.id).skill; weakCounts[skill] = (weakCounts[skill] || 0) + 1; });
    const weak = Object.entries(weakCounts).sort((a,b) => b[1]-a[1])[0]?.[0];
    const summaryContext = {weak, totalCount, correct, timed};
    const summaryTip = chooseTip("summary", summaryContext, tipContextKey("summary", session.id));
    const summaryCoach = summaryTip ? `<section class="summary-coach"><img src="assets/aecodito.webp" width="72" height="72" loading="lazy" decoding="async" alt=""><div><p class="eyebrow">Aecodito propone</p><h3>${htmlEscape(summaryTip.title)}</h3><p>${htmlEscape(tipText(summaryTip, summaryContext))}</p></div></section>` : "";
    const correction = session.mode === "simulation" ? `<details class="sim-corrections"><summary>Ver corrección del simulacro (${results.length} respondidas)</summary><div>${session.order.map((id,index) => { const item = byId.get(id); const response = session.responses[id]; const ordered = visualOptions(item, session.seed); const correctLetter = "ABCD"[ordered.findIndex(option => option.id === item.correct_option_id)]; const chosenLetter = response ? "ABCD"[ordered.findIndex(option => option.id === response.optionId)] : "—"; return `<article><div><b>${index + 1}. ${htmlEscape(pretty(item.skill))}</b><span class="${response?.correct ? "result-ok" : "result-bad"}">${chosenLetter} → ${correctLetter}</span></div><p>${htmlEscape(item.evidence)}</p></article>`; }).join("")}</div></details>` : "";
    const nextAction = weak ? `<button class="button primary" id="summaryPractice" type="button">Practicar 5 casos de ${htmlEscape(pretty(weak))}</button>` : `<button class="button primary" id="summaryNext" type="button">Ir a Inicio</button>`;
    $("#summaryBody").innerHTML = `<div class="summary-metrics"><div><span>Precisión</span><b>${pct(correct, totalCount)}</b><small>${correct}/${totalCount}</small></div><div><span>Ritmo de respuesta</span><b>${med === null ? "—" : `${med}s`}</b><small>mediana en aciertos</small></div><div><span>Aciertos en meta</span><b>${pct(timed, totalCount)}</b><small>${timed}/${totalCount}</small></div><div><span>Cobertura nueva</span><b>${newCount}</b><small>casos inéditos</small></div></div>${summaryCoach}${correction}<div class="dialog-actions"><button class="button" id="summaryHistory" type="button">Ver historial</button>${weak ? `<button class="button" id="summaryNext" type="button">Ir a Inicio</button>` : ""}${nextAction}</div>`;
    $("#summaryDialog").showModal();
    $("#summaryNext").addEventListener("click", () => { $("#summaryDialog").close(); showView("inicio"); });
    $("#summaryHistory").addEventListener("click", () => { $("#summaryDialog").close(); showView("historial"); });
    if (weak) $("#summaryPractice").addEventListener("click", () => { $("#summaryDialog").close(); startSession("skill", BANK.filter(item => item.skill === weak), 5, `Refuerzo · ${pretty(weak)}`); });
    $("#closeSummary").focus();
  }
  function closeWorkspace(restoreFocus = true) {
    stopTimer();
    $("#workspace").classList.add("hidden");
    $("#workspace").classList.remove("map-open");
    $("#app").removeAttribute("aria-hidden");
    $("#app").inert = false;
    document.body.style.overflow = "";
    if (restoreFocus && lastFocus instanceof HTMLElement) lastFocus.focus();
  }
  function openConfirm({eyebrow, title, text, cancel, accept, onAccept}) {
    confirmReturnFocus = document.activeElement;
    $("#confirmDialog .eyebrow").textContent = eyebrow;
    $("#confirmTitle").textContent = title;
    $("#confirmText").textContent = text;
    $("#cancelConfirm").textContent = cancel;
    $("#acceptConfirm").textContent = accept;
    confirmAction = onAccept;
    $("#confirmDialog").showModal();
    $("#cancelConfirm").focus();
  }
  function closeConfirm() {
    $("#confirmDialog").close();
    confirmAction = null;
    const focusTarget = confirmReturnFocus;
    confirmReturnFocus = null;
    if (focusTarget instanceof HTMLElement) focusTarget.focus();
  }
  function askToPause() {
    if (!active) { closeWorkspace(); return; }
    openConfirm({
      eyebrow: "Antes de salir",
      title: active.mode === "simulation" ? "¿Pausar el simulacro?" : "¿Pausar la sesión?",
      text: "Tu orden, respuestas y posición se guardarán en este dispositivo.",
      cancel: "Seguir entrenando",
      accept: "Pausar y salir",
      onAccept: () => { state.activeSession = active; save(); closeWorkspace(); active = null; },
    });
  }
  function submitSimulation() {
    const pending = active.order.filter(id => !active.responses[id]).length;
    if (!pending) { completeSession(true); return; }
    openConfirm({
      eyebrow: "Entrega del simulacro",
      title: `¿Entregar con ${pending} ${pending === 1 ? "pregunta pendiente" : "preguntas pendientes"}?`,
      text: "Las preguntas sin respuesta contarán como no resueltas. La corrección se mostrará después de entregar.",
      cancel: "Seguir resolviendo",
      accept: "Entregar ahora",
      onAccept: () => completeSession(true),
    });
  }
  function updateNetwork() {
    const online = navigator.onLine;
    $("#onlineState").textContent = online ? "Progreso local activo" : "Sin conexión · sesión activa";
    $("#onlineState").classList.toggle("offline", !online);
  }

  $("#accessBtn").addEventListener("click", enterApp);
  $("#retryBoot").addEventListener("click", boot);
  $("#showNav").addEventListener("click", () => setNav(true));
  $("#hideNav").addEventListener("click", () => setNav(false));
  $("#navBackdrop").addEventListener("click", () => setNav(false));
  $$("[data-view]").forEach(control => control.addEventListener("click", event => { event.preventDefault(); showView(control.dataset.view); }));
  $("#startMission").addEventListener("click", () => state.activeSession ? restoreActive() : startSession("daily", BANK, 10, "Misión diaria"));
  $("#nextAction").addEventListener("click", () => dueReviews().length ? showView("repaso") : startSession("daily", BANK, 10, "Misión diaria"));
  $("#tipPrev").addEventListener("click", () => cycleHomeTip(-1));
  $("#tipNext").addEventListener("click", () => cycleHomeTip(1));
  ["#topicFilter", "#skillFilter", "#starsFilter", "#countFilter"].forEach(selector => $(selector).addEventListener("change", updateFilterResult));
  $("#startFiltered").addEventListener("click", () => startSession("training", filteredBank(), Number($("#countFilter").value), "Entrenamiento dirigido"));
  $("#startReview").addEventListener("click", () => startSession("review", dueReviews().map(id => byId.get(id)), Math.min(10, dueReviews().length), "Repaso inteligente"));
  $$(".sim-start").forEach(button => button.addEventListener("click", () => startSession("simulation", BANK, Number(button.dataset.size), `Simulacro ${button.dataset.size}`)));
  $("#closeWorkspace").addEventListener("click", askToPause);
  $("#nextQuestion").addEventListener("click", nextQuestion);
  $("#prevQuestion").addEventListener("click", () => { if (active.index > 0) { active.index--; renderExercise(); } });
  $("#flagQuestion").addEventListener("click", () => { const id = currentExercise().id; active.flags = active.flags.includes(id) ? active.flags.filter(value => value !== id) : [...active.flags, id]; renderExercise(); });
  $("#submitSimulation").addEventListener("click", submitSimulation);
  $("#toggleSessionMap").addEventListener("click", () => setSessionMap(!isSessionMapOpen()));
  $("#closeSessionMap").addEventListener("click", () => setSessionMap(false));
  $("#cancelConfirm").addEventListener("click", closeConfirm); $("#cancelConfirmX").addEventListener("click", closeConfirm);
  $("#confirmDialog").addEventListener("cancel", event => { event.preventDefault(); closeConfirm(); });
  $("#acceptConfirm").addEventListener("click", () => { const action = confirmAction; const focusTarget = confirmReturnFocus; $("#confirmDialog").close(); confirmAction = null; confirmReturnFocus = null; if (focusTarget instanceof HTMLElement) focusTarget.focus(); if (action) action(); });
  $("#closeSummary").addEventListener("click", () => { $("#summaryDialog").close(); showView("inicio"); });
  window.addEventListener("online", updateNetwork); window.addEventListener("offline", updateNetwork); updateNetwork();
  window.addEventListener("resize", () => { if (!matchMedia("(max-width: 980px)").matches) $("#app").classList.remove("nav-open"); syncSessionMapForViewport(); });
  document.addEventListener("keydown", event => {
    if (event.ctrlKey || event.altKey || event.metaKey) return;
    if (event.key === "Escape") {
      if ($("#confirmDialog").open || $("#summaryDialog").open) return;
      if (!$("#workspace").classList.contains("hidden")) { event.preventDefault(); if (isSessionMapOpen()) setSessionMap(false); else askToPause(); return; }
      if ($("#app").classList.contains("nav-open")) setNav(false);
      return;
    }
    if (!active || $("#workspace").classList.contains("hidden") || $("#confirmDialog").open) return;
    const index = "ABCD".indexOf(event.key.toUpperCase()) >= 0 ? "ABCD".indexOf(event.key.toUpperCase()) : "1234".indexOf(event.key);
    if (index >= 0) { event.preventDefault(); const option = visualOptions(currentExercise())[index]; if (option) answer(option.id); }
  });
  boot();
})();
