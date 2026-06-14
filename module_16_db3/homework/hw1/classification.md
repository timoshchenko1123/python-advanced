## Типы связей между таблицами в схеме

![](../img/cinema_schema_diagram.png)

|                 Тип связи                 | Таблица 1 | Таблица 2       |
|:-----------------------------------------:|-----------|-----------------|
| many to many (таблица связи - movie_cast) | actors    | movie           |
|      many to many (movie_direction)       | movie     | director        |
|                one to many                | actors    | movie_cast      |
|                one to many                | movie     | movie_cast      |
|                one to many                | movie     | oscar_awarded   |
|                one to many                | movie     | movie_direction |
|                one to many                | director  | movie_direction |







