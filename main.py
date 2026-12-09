from db import db_connect, create_db, add_user, add_task, get_tasks

engine, Session = db_connect()
create_db(engine)
new_user = add_user(name='Артём', email='12artem2026@gmail.com', hashed_password='78595art')

