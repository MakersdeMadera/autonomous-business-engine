-- Monthly money report: sales of one month. Counts and sums only: never select a buyer's name or email.
-- Replace the two dates. Times in the database are UTC.
select
  status,
  kind,
  ("stripeSessionId" is not null) as through_payment_provider,
  coalesce("utmSource", '(none)') as came_from,
  count(*) as purchases,
  sum("amountCents") / 100.0 as amount,
  currency
from many_murders."Purchase"
where "createdAt" >= '2026-12-01' and "createdAt" < '2027-01-01'
group by 1, 2, 3, 4, currency
order by 1, 2;
