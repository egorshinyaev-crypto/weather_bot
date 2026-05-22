# нужно написать функцию для получения всех полей пользователя
# по его полю tg_chat_id

# вызвать эту функцию, когда пользователь нажимает на /start

from .connection import connect


def get_user_by_tg_chat_id(db_path: str, tg_chat_id: int) -> tuple | None:
    _, cursor = connect(db_path)
    cursor.execute('select * from users where tg_chat_id = ?;', [tg_chat_id])
    user = cursor.fetchone()
    return user


def add_user(db_path: str, tg_username: str, tg_chat_id: int) -> None:
    connection, cursor = connect(db_path)

    sql = '''insert into users(tg_username, tg_chat_id) values (?, ?)
    on conflict (tg_chat_id) do update set tg_username = ?;
    '''
    cursor.execute(sql, [tg_username, tg_chat_id, tg_username])
    connection.commit()
    print(f'User with {tg_username=} and {tg_chat_id=} added')
