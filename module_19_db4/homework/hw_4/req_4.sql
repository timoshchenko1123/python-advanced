select s.student_id,
       s.group_id,
       count(*) as overdue_count
from students s
    inner join assignments_grades ag
        on s.student_id = ag.student_id
    inner join assignments a
        on ag.assisgnment_id = a.assisgnment_id
where ag.date > a.due_date
group by s.student_id, s.group_id



select sg.group_id,
       avg(t.overdue_count) as avg_overdue,
       max(t.overdue_count) as max_overdue,
       min(t.overdue_count) as min_overdue
from students_groups sg
join (
    select s.student_id,
           s.group_id,
           count(*) as overdue_count
    from students s
        join assignments_grades ag
            on s.student_id = ag.student_id
        join assignments a
            on ag.assisgnment_id = a.assisgnment_id
    where ag.date > a.due_date
    group by s.student_id, s.group_id
) t
    on sg.group_id = t.group_id
group by sg.group_id;