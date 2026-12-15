-- Product tables for tender alerts. All access goes through the server
-- (service role). Row level security is on with no public policies.
create table if not exists tenders (
  id text primary key,                 -- source id, e.g. TED publication number
  source text not null default 'ted',
  published_on date not null,
  title text not null,
  buyer text not null default '',
  buyer_city text,
  country text not null,
  regions text[] not null default '{}',
  cpv_codes text[] not null default '{}',
  trade_slugs text[] not null default '{}',
  deadline date,
  estimated_value numeric,
  currency text,
  lot_count int not null default 1,
  lot_titles text[] not null default '{}',
  official_url text not null,
  summary text,                        -- plain-language summary, written by an agent
  summary_model text,
  first_seen_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists tenders_published on tenders (published_on desc);
create index if not exists tenders_deadline on tenders (deadline);
create index if not exists tenders_trades on tenders using gin (trade_slugs);
create index if not exists tenders_regions on tenders using gin (regions);

create table if not exists subscribers (
  id uuid primary key default gen_random_uuid(),
  email text not null unique,
  trade_slugs text[] not null default '{}',
  regions text[] not null default '{}',          -- empty means the whole country
  plan text not null default 'free' check (plan in ('free','paid')),
  status text not null default 'pending' check (status in ('pending','active','unsubscribed','bounced')),
  confirm_token uuid not null default gen_random_uuid(),
  unsubscribe_token uuid not null default gen_random_uuid(),
  stripe_customer_id text,
  consent_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists deliveries (
  id bigint generated always as identity primary key,
  subscriber_id uuid not null references subscribers(id) on delete cascade,
  kind text not null check (kind in ('daily','weekly','confirm')),
  tender_ids text[] not null default '{}',
  sent_at timestamptz not null default now(),
  provider_id text
);
create index if not exists deliveries_subscriber on deliveries (subscriber_id, sent_at desc);

create table if not exists ingest_runs (
  id bigint generated always as identity primary key,
  source text not null,
  started_at timestamptz not null default now(),
  finished_at timestamptz,
  reported int,
  fetched int,
  inserted int,
  error text
);

alter table tenders enable row level security;
alter table subscribers enable row level security;
alter table deliveries enable row level security;
alter table ingest_runs enable row level security;
