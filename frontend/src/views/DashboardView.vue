<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const auth = useAuthStore();
const router = useRouter();

const apiUrl = import.meta.env.VITE_API_URL;

const message = ref("");
const loading = ref(false);
const result = ref<any>(null);
const history = ref<any[]>([]);
const error = ref("");

function authHeaders() {
  return {
    "Content-Type": "application/json",
    Authorization: `Bearer ${auth.session?.access_token}`,
  };
}

async function runWorkflow() {
  if (!message.value.trim()) return;
  loading.value = true;
  error.value = "";
  try {
    const res = await fetch(`${apiUrl}/graph`, {
      method: "POST",
      headers: authHeaders(),
      body: JSON.stringify({ message: message.value }),
    });
    if (!res.ok) throw new Error(`Errore ${res.status}`);
    result.value = await res.json();
    await loadHistory();
  } catch (e: any) {
    error.value = e?.message || "Errore durante l'esecuzione del workflow.";
  } finally {
    loading.value = false;
  }
}

async function loadHistory() {
  const res = await fetch(`${apiUrl}/history`, { headers: authHeaders() });
  history.value = await res.json();
}

async function clearHistory() {
  await fetch(`${apiUrl}/history`, { method: "DELETE", headers: authHeaders() });
  await loadHistory();
}

async function onLogout() {
  await auth.logout();
  router.push({ name: "login" });
}

onMounted(loadHistory);
</script>

<template>
  <section class="page">
    <header class="topbar">
      <p class="email">{{ auth.user?.email }}</p>
      <button type="button" @click="onLogout">Logout</button>
    </header>

    <div class="composer">
      <textarea
        v-model="message"
        placeholder="Scrivi un messaggio..."
        rows="4"
      ></textarea>
      <button type="button" :disabled="loading" @click="runWorkflow">
        {{ loading ? "Elaborazione..." : "Esegui workflow" }}
      </button>
      <p v-if="error" class="error">{{ error }}</p>
    </div>

    <div v-if="result" class="card">
      <div class="field">
        <h3>Planner</h3>
        <p>{{ result.planner }}</p>
      </div>
      <div class="field">
        <h3>Worker</h3>
        <p>{{ result.worker }}</p>
      </div>
      <div class="field">
        <h3>Reviewer</h3>
        <p>{{ result.reviewer }}</p>
      </div>
      <div class="field">
        <h3>Final Answer</h3>
        <p>{{ result.final_answer }}</p>
      </div>
    </div>

    <div class="history">
      <div class="history-head">
        <h2>Cronologia</h2>
        <button type="button" @click="clearHistory">Cancella cronologia</button>
      </div>

      <p v-if="history.length === 0" class="empty">Nessuna conversazione.</p>

      <ul>
        <li v-for="item in history" :key="item.id">
          <span class="date">{{ item.created_at }}</span>
          <span class="user-msg">{{ item.user_message }}</span>
          <span class="answer">{{ item.final_answer }}</span>
        </li>
      </ul>
    </div>
  </section>
</template>

<style scoped>
.page {
  max-width: 720px;
  margin: 0 auto;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.email {
  margin: 0;
  color: #555;
}

.composer {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

textarea {
  width: 100%;
  box-sizing: border-box;
  padding: 0.75rem;
  font: inherit;
  border: 1px solid #ccc;
  border-radius: 6px;
  resize: vertical;
}

button {
  padding: 0.6rem 1rem;
  font: inherit;
  border: 1px solid #ccc;
  border-radius: 6px;
  background: #f3f3f3;
  cursor: pointer;
}

button:disabled {
  opacity: 0.6;
  cursor: default;
}

.error {
  margin: 0;
  color: #b00020;
}

.card {
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.field h3 {
  margin: 0 0 0.25rem;
  font-size: 0.95rem;
}

.field p {
  margin: 0;
  white-space: pre-wrap;
}

.history-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.history-head h2 {
  margin: 0;
}

.empty {
  color: #777;
}

.history ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.history li {
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 0.75rem;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.date {
  font-size: 0.8rem;
  color: #888;
}

.user-msg {
  font-weight: bold;
}

.answer {
  white-space: pre-wrap;
}
</style>
