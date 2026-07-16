from sqlalchemy import DDL, event

from db.models.student import Student


validate_student_phone_trigger = DDL("""
CREATE TRIGGER IF NOT EXISTS validate_student_phone_before_insert
BEFORE INSERT ON students
FOR EACH ROW
WHEN NOT (
    NEW.phone GLOB '+375(29)[0-9][0-9][0-9][0-9][0-9][0-9][0-9]'
    OR NEW.phone GLOB '+375(25)[0-9][0-9][0-9][0-9][0-9][0-9][0-9]'
    OR NEW.phone GLOB '+375(33)[0-9][0-9][0-9][0-9][0-9][0-9][0-9]'
    OR NEW.phone GLOB '+375(44)[0-9][0-9][0-9][0-9][0-9][0-9][0-9]'
    OR NEW.phone GLOB '+7(9[0-9][0-9])-[0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'
)
BEGIN
    SELECT RAISE(
        ABORT, 
        'Неправильный формат телефона. Expected +375(29)XXXXXXX, +375(25)XXXXXXX, +375(33)XXXXXXX, +375(44)XXXXXXX или +7(9XX)-XXX-XX-XX'
    );
END;
""")

event.listen(Student.__table__, "after_create", validate_student_phone_trigger)