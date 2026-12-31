-- Shared task board for the agent team.
create table if not exists tasks (
  id bigint generated always as identity primary key,
  business text not null,
  title text not null,
  detail text,
  owner_role text not null check (owner_role in
    ('coordinator','scout','builder','tester','debugger','design-system','designer','marketer','seller','support','finance')),
  status text not null default 'todo' check (status in
    ('todo','doing','review','failed','done','blocked_owner')),
  model_tier text not null default 'mid',
  attempts int not null default 0,
  deadline timestamptz,
  output_link text,
  created_by text not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists tasks_open on tasks (owner_role, status) where status <> 'done';

create table if not exists task_notes (
  id bigint generated always as identity primary key,
  task_id bigint not null references tasks(id) on delete cascade,
  author_role text not null,
  note text not null,
  created_at timestamptz not null default now()
);

create table if not exists spend_requests (
  id bigint generated always as identity primary key,
  business text not null,
  amount numeric not null,
  currency text not null default 'EUR',
  reason text not null,
  expected_return text,
  status text not null default 'pending' check (status in ('pending','approved','declined')),
  created_at timestamptz not null default now()
);

alter table tasks enable row level security;
alter table task_notes enable row level security;
alter table spend_requests enable row level security;
