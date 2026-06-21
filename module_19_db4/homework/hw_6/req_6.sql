select avg(grade) as avg_grade
from assignments_grades
where assisgnment_id in (
    select assisgnment_id
    from assignments
    where assignment_text like 'прочитать%'
       or assignment_text like 'выучить%'
);


select avg(a_g.grade) as avg_grade
from assignments_grades a_g
inner join assignments a
      on a.assisgnment_id = a_g.assisgnment_id
where a.assignment_text like 'прочитать%'
      or a.assignment_text like 'выучить%';