-- Tabella usata da app/services/conversations.py
-- Esegui questo script nel SQL Editor di Supabase (progetto sewiomimhwzqejgjwfeo).

create table if not exists public.conversations (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users (id) on delete cascade,
  user_message text,
  planner_output text,
  worker_output text,
  reviewer_output text,
  final_answer text,
  created_at timestamptz not null default now()
);

-- Row Level Security: ogni utente vede/gestisce solo le proprie conversazioni.
alter table public.conversations enable row level security;

create policy "conversations_select_own"
  on public.conversations for select
  using (auth.uid() = user_id);

create policy "conversations_insert_own"
  on public.conversations for insert
  with check (auth.uid() = user_id);

create policy "conversations_delete_own"
  on public.conversations for delete
  using (auth.uid() = user_id);
