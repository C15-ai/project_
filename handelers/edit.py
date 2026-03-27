def edit(post_id, post):

    body = f"""
    <html>
    <head>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f0f4f8;
            margin: 0;
            padding: 0;
        }}

        .container {{
            max-width: 500px;
            margin: 50px auto;
            background-color: #ffffff;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        }}

        h2 {{
            text-align: center;
            color: #2c3e50;
            margin-bottom: 20px;
        }}

        input[type="text"], textarea {{
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 8px;
            border: 1px solid #ccc;
            font-size: 16px;
            outline: none;
            transition: 0.3s;
        }}

        input[type="text"]:focus, textarea:focus {{
            border-color: #c8a97e;
            box-shadow: 0 0 5px rgba(200,169,126,0.5);
        }}

        button {{
            width: 100%;
            padding: 12px;
            background-color: #c8a97e;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            transition: 0.3s;
        }}

        button:hover {{
            background-color: #a8895f;
            transform: scale(1.05);
        }}
    </style>
    </head>

    <body>
        <div class="container">
            <h2>Edit Post</h2>
            <form method="post" action="/edit">
                <input type="hidden" name="id" value="{post_id}">
                <input type="text" name="title" value="{post[1]}" placeholder="Title" required>
                <textarea name="content" placeholder="Content" rows="6" required>{post[2]}</textarea>
                <button>Update Post</button>
            </form>
        </div>
    </body>
    </html>
    """
    return body