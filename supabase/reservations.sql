begin;

create table if not exists public.consultation_reservations (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  name text not null check (char_length(btrim(name)) between 1 and 100),
  phone text not null check (char_length(phone) <= 32 and phone ~ '^\+?[0-9 ()-]+$'
    and char_length(regexp_replace(phone, '[^0-9]', '', 'g')) between 8 and 15),
  email text not null check (char_length(email) <= 254
    and email ~ '^[^[:space:]@]+@[^[:space:]@]+\.[^[:space:]@]+$'),
  consent boolean not null check (consent)
);

alter table public.consultation_reservations enable row level security;
revoke all on public.consultation_reservations from public, anon, authenticated;
grant insert (name, phone, email, consent) on public.consultation_reservations to anon;

drop policy if exists "Submit consultation reservation" on public.consultation_reservations;
create policy "Submit consultation reservation"
  on public.consultation_reservations for insert to anon
  with check (consent);

commit;
