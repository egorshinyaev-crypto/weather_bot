from .connection import connect


def create_users_table(db_path: str) -> None:
    connection, cursor = connect(db_path)

    cursor.execute('''
        create table if not exists users(
            id integer primary key autoincrement,
            tg_username text unique,
            tg_chat_id bigint unique
        );
''')
    connection.commit()
    print('users table created')
    connection.close()


def create_weather_table(db_path: str):
    connection, cursor = connect(db_path)

    cursor.execute('''
                create table if not exists weather(
                   id integer primary key autoincrement,
                   city text,
                   temperature float,
                   feels_like float,
                   created_at text,
                   user_id integer,
                   foreign key(user_id) references users(id)
                );
                ''')
    connection.commit()
    print('weather table created')
    connection.close()