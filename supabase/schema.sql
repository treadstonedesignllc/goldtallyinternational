-- Gold Tally International: My Gold Vault schema
create extension if not exists pg_net;
create extension if not exists pg_cron;

-- 1. Profiles: one row per signed-in person
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  country text not null default 'US',
  language text not null default 'en',
  currency text not null default 'USD',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.profiles enable row level security;
drop policy if exists "own profile read" on public.profiles;
drop policy if exists "own profile write" on public.profiles;
drop policy if exists "own profile update" on public.profiles;
create policy "own profile read" on public.profiles for select using (auth.uid() = id);
create policy "own profile write" on public.profiles for insert with check (auth.uid() = id);
create policy "own profile update" on public.profiles for update using (auth.uid() = id) with check (auth.uid() = id);

-- 2. Holdings: each piece of gold a person owns
create table if not exists public.holdings (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  item_type text not null check (char_length(item_type) <= 30),
  label text check (char_length(label) <= 80),
  weight_g numeric(12,4) not null check (weight_g > 0 and weight_g < 1000000),
  stone_g numeric(12,4) not null default 0 check (stone_g >= 0),
  karat text not null check (karat in ('24','22','21','18','14','10','9','trad')),
  entered jsonb not null default '{}'::jsonb,
  bought_on date,
  bought_price numeric(16,2) check (bought_price >= 0),
  bought_currency text check (char_length(bought_currency) = 3),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists holdings_user_idx on public.holdings(user_id);
alter table public.holdings enable row level security;
drop policy if exists "own holdings" on public.holdings;
create policy "own holdings" on public.holdings for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 3. Local market rates (BAJUS and others), readable by everyone, written only by the server
create table if not exists public.local_rates (
  country text not null,
  metal text not null default 'gold',
  karat text not null,
  price_per_gram numeric(16,4) not null,
  currency text not null,
  source text not null,
  source_url text,
  fetched_at timestamptz not null default now(),
  primary key (country, metal, karat)
);
alter table public.local_rates enable row level security;
drop policy if exists "rates are public" on public.local_rates;
create policy "rates are public" on public.local_rates for select using (true);

create table if not exists public.local_rates_history (
  id bigint generated always as identity primary key,
  country text not null, metal text not null, karat text not null,
  price_per_gram numeric(16,4) not null, currency text not null, source text not null,
  recorded_at timestamptz not null default now()
);
alter table public.local_rates_history enable row level security;
drop policy if exists "rate history is public" on public.local_rates_history;
create policy "rate history is public" on public.local_rates_history for select using (true);

-- 4. BAJUS fetcher: request the page, then parse the latest response with SQL
create or replace function public.bajus_request() returns bigint
language plpgsql security definer set search_path = public, net as $$
declare rid bigint;
begin
  select net.http_get('https://www.bajus.org/gold-price', headers => '{"User-Agent":"GoldTallyInternational/1.0 (+https://www.goldtallyinternational.com)"}'::jsonb, timeout_milliseconds => 20000) into rid;
  return rid;
end $$;

create or replace function public.bajus_parse() returns int
language plpgsql security definer set search_path = public, net as $$
declare
  body text; n int := 0; r record; plain text; price numeric; k text; m text;
begin
  select content into body from net._http_response
   where status_code = 200 and content like '%BDT/GRAM%'
   order by created desc limit 1;
  if body is null then return 0; end if;
  plain := regexp_replace(body, '<[^>]+>', ' ', 'g');
  plain := regexp_replace(plain, '\s+', ' ', 'g');
  for r in select (regexp_matches(plain, '(22 KARAT|21 KARAT|18 KARAT|TRADITIONAL) (Gold|Silver)[^0-9]*?([0-9][0-9,]*(?:\.[0-9]+)?) BDT/GRAM', 'gi')) as g loop
    k := case upper(r.g[1]) when '22 KARAT' then '22' when '21 KARAT' then '21' when '18 KARAT' then '18' else 'trad' end;
    m := lower(r.g[2]);
    price := replace(r.g[3], ',', '')::numeric;
    if price > 0 then
      if not exists (select 1 from local_rates where country='BD' and metal=m and karat=k and price_per_gram=price) then
        insert into local_rates_history(country, metal, karat, price_per_gram, currency, source) values ('BD', m, k, price, 'BDT', 'BAJUS');
      end if;
      insert into local_rates(country, metal, karat, price_per_gram, currency, source, source_url, fetched_at)
      values ('BD', m, k, price, 'BDT', 'BAJUS', 'https://www.bajus.org/gold-price', now())
      on conflict (country, metal, karat) do update set price_per_gram = excluded.price_per_gram, fetched_at = now();
      n := n + 1;
    end if;
  end loop;
  return n;
end $$;

revoke all on function public.bajus_request() from public, anon, authenticated;
revoke all on function public.bajus_parse() from public, anon, authenticated;

-- The hourly BAJUS fetch is OFF: bajus.org refuses automated requests (HTTP 403), and we do not work around that.
-- Update BD rates from https://www.bajus.org/gold-price with:
--   update public.local_rates set price_per_gram = <new>, fetched_at = now() where country='BD' and metal='gold' and karat='22';

-- Website permissions (RLS still limits holdings and profiles to their owner)
grant usage on schema public to anon, authenticated;
grant select on public.local_rates, public.local_rates_history to anon, authenticated;
grant select, insert, update, delete on public.holdings to authenticated;
grant select, insert, update on public.profiles to authenticated;
revoke all on public.holdings, public.profiles from anon;
revoke truncate, references, trigger on public.local_rates, public.local_rates_history, public.holdings, public.profiles from anon, authenticated;
