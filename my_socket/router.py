from handelers.create_post import create_post
from handelers.not_found import not_found
from handelers.post_list import list_post
from handelers.update_post import update_post



def handle_request(request:bytes,client_socket) -> bytes:
    try:
        text = request.decode("utf-8", errors="ignore")
        line = text.split("\r\n", 1)[0]
        method, path, _ = line.split(" ")
        print(line)
    except Exception:
        method = path = ""


    if method == "GET" and path == "/":
       return list_post()
    if method == "POST" and path == "/":
        return create_post(request)
    if method == "POST" and path == "/update":
        return update_post(request)


    else:
        # print(not_found(request))
        return not_found(request)




