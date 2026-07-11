<script setup lang="ts">
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const auth = useAuthStore();
const router = useRouter();

const email = ref("");
const password = ref("");
const error = ref("");

async function onLogin() {
  error.value = "";
  try {
    await auth.login(email.value, password.value);
    router.push({ name: "dashboard" });
  } catch (e) {
    error.value = (e as Error).message;
  }
}

async function onSignup() {
  error.value = "";
  try {
    await auth.signup(email.value, password.value);
    if (auth.isAuthenticated) router.push({ name: "dashboard" });
  } catch (e) {
    error.value = (e as Error).message;
  }
}
</script>

<template>
  <section class="page">
    <form class="auth" @submit.prevent="onLogin">
      <input v-model="email" type="email" placeholder="Email" required />
      <input
        v-model="password"
        type="password"
        placeholder="Password"
        required
      />
      <button type="submit">Login</button>
      <button type="button" @click="onSignup">Signup</button>
      <p v-if="error" class="auth__error">{{ error }}</p>
    </form>
  </section>
</template>
