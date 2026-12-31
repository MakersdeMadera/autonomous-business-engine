-- Daily fault check, part 2: is anything stuck? Counts only: never select names, addresses or message texts.
-- Run against schema many_murders. Every row with n > 0 is a fault, except rows marked "info".
select 'message waiting over 30 min with no answer' as what, count(*) as n
  from many_murders."InstagramItem"
  where id not like 'test:%' and status in ('waiting','working','retry') and "createdAt" < now() - interval '30 minutes'
union all
-- WhatsApp and email cases reach the owner within minutes. Instagram ones are told by a check that runs
-- five times a day with a 12-hour gap overnight, so they count as a fault only after 14 hours.
select 'message the assistant passed or failed, owner not told in time', count(*)
  from many_murders."InstagramItem"
  where id not like 'test:%' and status in ('passed','failed') and "ownerToldAt" is null
    and "createdAt" < now() - case when kind in ('whatsapp','email') then interval '1 hour' else interval '14 hours' end
union all
select 'payment started over 2 hours ago and never finished (last 2 days; info, some buyers just leave)', count(*)
  from many_murders."Purchase"
  where status = 'pending' and "createdAt" between now() - interval '2 days' and now() - interval '2 hours'
union all
select 'post that failed to publish', count(*)
  from many_murders."MarketingPost" where status = 'failed' or error is not null
union all
select 'game live but untouched for over 8 hours', count(*)
  from many_murders."Event" where status = 'live' and "updatedAt" < now() - interval '8 hours'
union all
select 'visits counted yesterday (info; 0 on a normal day means the counter broke)', coalesce(sum(count),0)
  from many_murders."TrafficDaily" where day = current_date - 1 and coalesce("utmSource",'') <> 'claude-check';
