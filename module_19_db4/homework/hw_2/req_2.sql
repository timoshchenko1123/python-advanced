select s.full_name,
       avg(grade) as avg_grade
from students s
inner join assignments_grades a_g
    on s.student_id = a_g.student_id
group by a_g.student_id
order by avg_grade desc
limit 1