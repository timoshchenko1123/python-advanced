select s.full_name as student_name
from students s
inner join students_groups s_g
    on s.group_id = s_g.group_id
where s_g.teacher_id = (
    select a.teacher_id
    from assignments a
    inner join assignments_grades a_g
        on a.assisgnment_id = a_g.assisgnment_id
    group by a.teacher_id
    order by avg(grade) desc
    limit 1
)


select s.full_name as student_name
from students s
inner join students_groups s_g
    on s.group_id = s_g.group_id
inner join (
    select a.teacher_id
    from assignments a
    inner join assignments_grades a_g
        on a.assisgnment_id = a_g.assisgnment_id
    group by a.teacher_id
    order by avg(grade) desc
    limit 1
) best_teacher
on s_g.teacher_id = best_teacher.teacher_id