create table if not exists public.twiggy_restaurants (
    id varchar primary key, data json not null
);
create table if not exists public.twiggy_dishes (
    id varchar primary key, data json not null
);
create table if not exists public.twiggy_users (
    id varchar primary key, data json not null
);
create table if not exists public.twiggy_orders (
    id varchar primary key, owner varchar not null, data json not null
);
create index if not exists ix_twiggy_orders_owner on public.twiggy_orders(owner);
create table if not exists public.twiggy_tokens (
    digest varchar primary key, owner varchar not null, expires double precision not null
);

-- All commerce reads and writes go through authenticated FastAPI or MCP handlers.
alter table public.twiggy_users enable row level security;
alter table public.twiggy_tokens enable row level security;
alter table public.twiggy_orders enable row level security;
alter table public.twiggy_restaurants enable row level security;
alter table public.twiggy_dishes enable row level security;
revoke all on public.twiggy_users, public.twiggy_tokens, public.twiggy_orders,
    public.twiggy_restaurants, public.twiggy_dishes from anon, authenticated;
