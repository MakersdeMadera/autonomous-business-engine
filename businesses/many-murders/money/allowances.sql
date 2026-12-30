-- Weekly watch: how much of each free allowance this month has used. Counts only.
-- The game's own WhatsApp messages to guests during a night are not in this table; see README.
select kind,
       count(*) filter (where status = 'replied') as answered,
       count(*) as arrived
from many_murders."InstagramItem"
where id not like 'test:%' and "createdAt" >= date_trunc('month', now())
group by kind order by kind;
