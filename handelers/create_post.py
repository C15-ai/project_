from urllib.parse import parse_qs
from handelers.post_list import list_post
from db.conect import DBManager


def create_post(body):
    data = parse_qs(body)
    title = data.get("title",[""])[0]
    content = data.get("content",[""])[0]


    with DBManager() as cur:
        cur.execute("insert into posting (title,content) values (%s, %s)",(title, content))
    return list_post()