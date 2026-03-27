
create table if not exists posting(
    id serial primary key ,
    title varchar(255),
    content text
);