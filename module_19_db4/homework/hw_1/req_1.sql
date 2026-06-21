select a.teacher_id, t.full_name,
        round(avg(grade), 2) as avg_grade
from assignments a
         inner join assignments_grades a_g
                    on a.assisgnment_id = a_g.assisgnment_id
                    inner join teachers t on t.teacher_id = a.teacher_id
group by a.teacher_id
order by avg_grade
limit 1

