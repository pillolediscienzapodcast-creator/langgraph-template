import { createApp } from "vue";
import { createPinia } from "pinia";
import App from "./App.vue";
import { router } from "./router";
import { useAuthStore } from "./stores/auth";
import "./style.css";

const app = createApp(App);

app.use(createPinia());

// Recupero della sessione prima del mount, così le route protette
// funzionano già al primo caricamento.
const auth = useAuthStore();
auth.fetchSession().finally(() => {
  app.use(router);
  app.mount("#app");
});
