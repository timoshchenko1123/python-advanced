create table if not exists actors(
    act_id integer primary key autoincrement,
    act_first_name varchar(50) not null,
    act_last_name varchar(50) not null,
    act_gender varchar(1) not null
);

create table if not exists movie(
    mov_id integer primary key autoincrement,
    mov_title varchar(50) not null
);

create table if not exists director(
    dir_id integer primary key autoincrement,
    dir_first_name varchar(50) not null,
    dir_last_name varchar(50) not null
);

create table if not exists movie_cast(
    act_id integer not null,
    mov_id integer not null,
    role varchar(50) not null,
    primary key (act_id, mov_id),
    foreign key (act_id) references actors(act_id) on delete cascade,
    foreign key (mov_id) references movie(mov_id) on delete cascade
);

create table if not exists oscar_awarded(
    award_id integer primary key autoincrement,
    mov_id integer not null,
    foreign key (mov_id) references movie(mov_id) on delete cascade
);

create table if not exists movie_direction(
    dir_id integer not null,
    mov_id integer not null,
    primary key (dir_id, mov_id),
    foreign key (dir_id) references director(dir_id) on delete cascade,
    foreign key (mov_id) references movie(mov_id) on delete cascade
);





