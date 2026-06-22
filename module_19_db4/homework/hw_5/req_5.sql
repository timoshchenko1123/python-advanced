select group_id,
       count(*) as total_students
from students
group by group_id;


select s.group_id,
       avg(ag.grade) as avg_grade
from students s
    join assignments_grades ag
        on s.student_id = ag.student_id
group by s.group_id;


select s.group_id,
       count(*) as not_submitted
from students s
left join assignments_grades ag
    on s.student_id = ag.student_id
where ag.grade_id is null
group by s.group_id;


select s.group_id,
       count(distinct s.student_id) as overdue_students
from students s
    join assignments_grades ag
        on s.student_id = ag.student_id
    join assignments a
        on ag.assisgnment_id = a.assisgnment_id
where ag.date > a.due_date
group by s.group_id;


select s.group_id,
       count(*) as retry_count
from (
    select student_id,
           assisgnment_id
    from assignments_grades
    group by student_id, assisgnment_id
    having count(*) > 1
) r
join students s
    on s.student_id = r.student_id
group by s.group_id;