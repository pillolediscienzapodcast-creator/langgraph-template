import { defineStore } from "pinia";
import type { Session, User } from "@supabase/supabase-js";
import { supabase } from "../lib/supabase";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    user: null as User | null,
    session: null as Session | null,
  }),
  getters: {
    isAuthenticated: (state) => !!state.session,
  },
  actions: {
    async signup(email: string, password: string) {
      const { data, error } = await supabase.auth.signUp({ email, password });
      if (error) throw error;
      this.session = data.session;
      this.user = data.user;
    },
    async login(email: string, password: string) {
      const { data, error } = await supabase.auth.signInWithPassword({
        email,
        password,
      });
      if (error) throw error;
      this.session = data.session;
      this.user = data.user;
    },
    async logout() {
      await supabase.auth.signOut();
      this.session = null;
      this.user = null;
    },
    async fetchSession() {
      const { data } = await supabase.auth.getSession();
      this.session = data.session;
      this.user = data.session?.user ?? null;
    },
  },
});
