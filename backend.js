(() => {
  "use strict";

  const CONFIG = Object.freeze({
    url: "https://ldcczlrarmmvreokpbdq.supabase.co",
    publishableKey: "sb_publishable_imRx3FAMaLJktRYqG92sPQ_P6_8xFKn",
    authEmail: "brenda@trainerlectura.app",
    bankVersion: "2026-09-09",
  });
  const allowedRoles = new Set(["content_reviewer", "admin"]);
  const bank = () => typeof BANK === "undefined" ? [] : BANK;
  let client = null;
  let currentUser = null;
  let currentProfile = null;
  let authSubscription = null;

  const iso = value => value ? new Date(value).toISOString() : null;
  const requireClient = () => {
    if (!client) throw new Error("El servicio de sincronización no está disponible.");
    return client;
  };
  const requireUser = () => {
    if (!currentUser?.id) throw new Error("Tu sesión expiró. Vuelve a ingresar.");
    return currentUser;
  };
  const errorMessage = error => {
    const message = String(error?.message || "No se pudo completar la operación.");
    if (/invalid login credentials/i.test(message)) return "Usuario o contraseña incorrectos.";
    if (/failed to fetch|network|load failed/i.test(message)) return "No pudimos conectar con el servidor. Revisa tu conexión e inténtalo otra vez.";
    if (/jwt|session|token/i.test(message)) return "Tu sesión venció. Ingresa nuevamente.";
    return message;
  };
  const assert = (error, fallback) => {
    if (error) throw new Error(errorMessage(error) || fallback);
  };
  const timeout = (promise, milliseconds = 12000) => Promise.race([
    promise,
    new Promise((_, reject) => window.setTimeout(() => reject(new Error("La conexión tardó demasiado.")), milliseconds)),
  ]);

  function initialize(onAuthChange) {
    if (!window.supabase?.createClient) throw new Error("No se pudo cargar el cliente seguro de Supabase.");
    if (!client) {
      client = window.supabase.createClient(CONFIG.url, CONFIG.publishableKey, {
        auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: false },
      });
    }
    authSubscription?.unsubscribe?.();
    const result = client.auth.onAuthStateChange((event, session) => {
      currentUser = session?.user || null;
      if (event === "SIGNED_OUT") currentProfile = null;
      if (typeof onAuthChange === "function") onAuthChange(event, session || null);
    });
    authSubscription = result?.data?.subscription || null;
    return client;
  }

  async function restoreSession() {
    const sdk = requireClient();
    const { data, error } = await timeout(sdk.auth.getSession(), 10000);
    assert(error);
    if (!data?.session) return null;
    const verified = await timeout(sdk.auth.getUser(), 10000);
    assert(verified.error);
    currentUser = verified.data?.user || null;
    return currentUser ? data.session : null;
  }

  async function signIn(username, password) {
    const normalized = String(username || "").trim().toLowerCase();
    if (normalized !== "brenda") throw new Error("Ese usuario no está habilitado en TrainerLectura.");
    if (!password) throw new Error("Escribe tu contraseña.");
    const { data, error } = await timeout(requireClient().auth.signInWithPassword({ email: CONFIG.authEmail, password }), 12000);
    assert(error);
    if (!data?.session?.user) throw new Error("No se pudo verificar la sesión.");
    currentUser = data.session.user;
    return data.session;
  }

  async function signOut() {
    const { error } = await requireClient().auth.signOut({ scope: "local" });
    assert(error);
    currentUser = null;
    currentProfile = null;
  }

  async function loadProfile() {
    const user = requireUser();
    const { data, error } = await requireClient().from("tl_profiles")
      .select("user_id,username,display_name,account_role,timezone,preferences,updated_at")
      .eq("user_id", user.id).maybeSingle();
    assert(error);
    if (!data) throw new Error("Tu perfil aún no está provisionado. Contacta al administrador.");
    currentProfile = data;
    return data;
  }

  async function pullState() {
    const user = requireUser();
    const { data, error } = await requireClient().from("tl_user_state")
      .select("state,state_version,client_updated_at,updated_at")
      .eq("user_id", user.id).maybeSingle();
    assert(error);
    return data || null;
  }

  function sessionRow(session, status = "completed") {
    const responses = Object.values(session.responses || {}).filter(Boolean);
    const correct = responses.filter(item => item.correct);
    const withinTarget = responses.filter(item => item.withinTime);
    const seconds = correct.map(item => Number(item.seconds || 0)).sort((a, b) => a - b);
    const middle = Math.floor(seconds.length / 2);
    const medianSeconds = !seconds.length ? null : (seconds.length % 2 ? seconds[middle] : Math.round((seconds[middle - 1] + seconds[middle]) / 2));
    const weakness = {};
    Object.entries(session.responses || {}).forEach(([exerciseId, response]) => {
      if (response?.withinTime) return;
      const exercise = bank().find(item => item.id === exerciseId);
      if (exercise?.skill) weakness[exercise.skill] = (weakness[exercise.skill] || 0) + 1;
    });
    const weakSkill = Object.entries(weakness).sort((a, b) => b[1] - a[1])[0]?.[0] || null;
    return {
      user_id: requireUser().id,
      id: String(session.id),
      mode: ["daily", "training", "review", "simulation", "skill", "mirror", "legacy"].includes(session.mode) ? session.mode : "training",
      label: String(session.label || session.mode || "Entrenamiento").slice(0, 120),
      status,
      seed: Number.isSafeInteger(Number(session.seed)) ? Number(session.seed) : null,
      bank_version: CONFIG.bankVersion,
      exercise_order: Array.isArray(session.order) ? session.order : [],
      response_count: responses.length,
      correct_count: correct.length,
      within_target_count: withinTarget.length,
      median_seconds: medianSeconds,
      new_count: Number(session.newAtStart || 0),
      weak_skill: weakSkill,
      started_at: iso(session.startedAt || Date.now()),
      completed_at: status === "completed" ? iso(session.completedAt || Date.now()) : null,
    };
  }

  function attemptRow(attempt) {
    const exercise = bank().find(item => item.id === attempt.exerciseId);
    if (!exercise) return null;
    const chosen = exercise.options?.find(option => option.id === attempt.optionId);
    return {
      user_id: requireUser().id,
      id: String(attempt.id).slice(0, 220),
      session_id: String(attempt.sessionId || "legacy").slice(0, 120),
      exercise_id: exercise.id,
      mode: String(attempt.mode || "training").slice(0, 120),
      option_id: String(attempt.optionId || "").slice(0, 16),
      skill: exercise.skill,
      topic: exercise.topic,
      stars: exercise.stars,
      seconds: Math.max(1, Math.min(3600, Number(attempt.seconds || 1))),
      target_seconds: exercise.target_seconds,
      correct: Boolean(attempt.correct),
      within_target: Boolean(attempt.withinTime),
      first_seen: Boolean(attempt.firstSeen),
      trap: chosen?.trap || exercise.trap || null,
      attempted_at: iso(attempt.at || Date.now()),
    };
  }

  function exerciseRows(state) {
    const ids = new Set([...Object.keys(state.seen || {}), ...Object.keys(state.reviews || {})]);
    return [...ids].map(exerciseId => {
      const seen = state.seen?.[exerciseId] || {};
      const review = state.reviews?.[exerciseId] || {};
      return {
        user_id: requireUser().id,
        exercise_id: exerciseId,
        seen_count: Math.max(0, Number(seen.count || 0)),
        correct_count: Math.max(0, Math.min(Number(seen.correct || 0), Number(seen.count || 0))),
        last_at: iso(seen.lastAt),
        review_stage: Math.max(0, Math.min(3, Number(review.stage || 0))),
        due_at: review.dueAt && Number.isFinite(review.dueAt) && review.dueAt < 8.64e15 ? iso(review.dueAt) : null,
        last_wrong_at: iso(review.lastWrongAt),
      };
    });
  }

  async function insertMissingAttempts(rows) {
    if (!rows.length) return;
    const sdk = requireClient();
    for (let start = 0; start < rows.length; start += 150) {
      const chunk = rows.slice(start, start + 150);
      const ids = chunk.map(row => row.id);
      const existing = await sdk.from("tl_attempts").select("id").in("id", ids);
      assert(existing.error);
      const known = new Set((existing.data || []).map(row => row.id));
      const missing = chunk.filter(row => !known.has(row.id));
      if (!missing.length) continue;
      const inserted = await sdk.from("tl_attempts").insert(missing);
      if (inserted.error && inserted.error.code !== "23505") assert(inserted.error);
    }
  }

  async function pushState(state) {
    const sdk = requireClient();
    const user = requireUser();
    const sessions = (state.sessions || []).map(session => sessionRow(session, "completed"));
    if (state.activeSession) sessions.push(sessionRow(state.activeSession, "paused"));
    const attempts = (state.history || []).map(attemptRow).filter(Boolean);
    const exercises = exerciseRows(state);
    const stateWrite = sdk.from("tl_user_state").upsert({
      user_id: user.id,
      state,
      state_version: Number(state.version || 2),
      client_updated_at: iso(state.lastSavedAt || Date.now()),
    }, { onConflict: "user_id" });
    const sessionWrite = sessions.length
      ? sdk.from("tl_sessions").upsert(sessions, { onConflict: "user_id,id" })
      : Promise.resolve({ error: null });
    const exerciseWrite = exercises.length
      ? sdk.from("tl_exercise_state").upsert(exercises, { onConflict: "user_id,exercise_id" })
      : Promise.resolve({ error: null });
    const [stateResult, sessionResult, exerciseResult] = await Promise.all([stateWrite, sessionWrite, exerciseWrite]);
    assert(stateResult.error); assert(sessionResult.error); assert(exerciseResult.error);
    await insertMissingAttempts(attempts);
    return { syncedAt: Date.now(), attempts: attempts.length, sessions: sessions.length };
  }

  async function coach(body) {
    const { data, error } = await timeout(requireClient().functions.invoke("trainer-coach", { body }), 15000);
    assert(error);
    if (!data?.ok || !data?.reply) throw new Error(data?.message || "Aecodito no pudo responder ahora.");
    return data;
  }

  async function ingestMarkdown(fileName, markdown) {
    const { data, error } = await timeout(requireClient().functions.invoke("trainer-ingest-md", {
      body: { file_name: fileName, markdown },
    }), 30000);
    assert(error);
    if (!data?.ok) throw new Error(data?.message || "El archivo no superó la validación del servidor.");
    return data;
  }

  async function listLibrary() {
    requireUser();
    const sdk = requireClient();
    const [imports, drafts] = await Promise.all([
      sdk.from("tl_content_imports").select("id,file_name,title,topics,skills,status,validation,error_code,created_at").order("created_at", { ascending: false }).limit(30),
      sdk.from("tl_exercise_drafts").select("id,import_id,ordinal,payload,validation,status,reviewer_note,model,created_at").order("created_at", { ascending: false }).limit(80),
    ]);
    assert(imports.error); assert(drafts.error);
    return { imports: imports.data || [], drafts: drafts.data || [] };
  }

  async function listApprovedDrafts() {
    requireUser();
    const { data, error } = await requireClient().from("tl_exercise_drafts")
      .select("id,import_id,ordinal,payload,validation,status,model,created_at,updated_at")
      .eq("status", "approved").order("updated_at", { ascending: true }).limit(300);
    assert(error);
    return data || [];
  }

  async function updateDraft(id, status, reviewerNote) {
    if (!allowedRoles.has(currentProfile?.account_role)) throw new Error("Tu perfil no tiene permiso de revisión.");
    if (!["needs_review", "approved", "rejected"].includes(status)) throw new Error("Estado de revisión inválido.");
    const { data, error } = await requireClient().from("tl_exercise_drafts")
      .update({ status, reviewer_note: String(reviewerNote || "").trim().slice(0, 1200), updated_at: new Date().toISOString() })
      .eq("id", id).select("id,status,reviewer_note").single();
    assert(error);
    return data;
  }

  window.TLBackend = Object.freeze({
    CONFIG,
    initialize,
    restoreSession,
    signIn,
    signOut,
    loadProfile,
    pullState,
    pushState,
    coach,
    ingestMarkdown,
    listLibrary,
    listApprovedDrafts,
    updateDraft,
    canReview: () => allowedRoles.has(currentProfile?.account_role),
    getProfile: () => currentProfile,
    getUser: () => currentUser,
    errorMessage,
  });
})();
