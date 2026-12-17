-- KS3 workbooks: the "Start here" term page gets its own switch (lesson START, sorted first, no key).
-- Groups that already have any lesson of a workbook open keep their Start here page open.
insert into abity.lessons (item, lesson, title, sort)
select item, 'START', 'Start here', 0 from abity.items i
where exists (select 1 from abity.lessons l where l.item = i.item and l.lesson = 'L1')
on conflict do nothing;
insert into abity.switches (group_id, item, lesson)
select distinct s.group_id, s.item, 'START' from abity.switches s
where exists (select 1 from abity.lessons l where l.item = s.item and l.lesson = 'START')
on conflict do nothing;
