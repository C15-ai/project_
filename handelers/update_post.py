from urllib.parse import parse_qs
from handelers.post_list import list_post
from db.conect import DBManager
from units.http import response

def update_post(body):
    body = "<h1>Update Page</h1>"
    return response(body)