from units.http import response


def not_found(request):
    with open('C:/Users/Momin/PythonProject1networking_project/templates/not found.html') as f:
        body = f.read()
    return response(body)
