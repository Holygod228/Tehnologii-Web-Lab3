#!/usr/bin/env python3
import os
import sys
from urllib.parse import parse_qs


def read_form_data():
    method = os.environ.get("REQUEST_METHOD", "GET").upper()
    if method == "POST":
        try:
            content_length = int(os.environ.get("CONTENT_LENGTH", "0"))
        except ValueError:
            content_length = 0
        raw_data = sys.stdin.read(content_length) if content_length > 0 else ""
    else:
        raw_data = os.environ.get("QUERY_STRING", "")

    return parse_qs(raw_data, keep_blank_values=True, encoding="utf-8", errors="replace")


form = read_form_data()


def get_value(form_data, key, default):
    values = form_data.get(key)
    if values is None:
        return default
    return values[0]


nume = get_value(form, 'nume', 'Nume nespecificat')
email = get_value(form, 'email', 'Email nespecificat')
curs = get_value(form, 'curs', 'Curs neselectat')


with open("date_utilizatori.txt", "a", encoding="utf-8") as f:
    line = f"Nume: {nume} | Email: {email} | Curs: {curs}\n"
    f.write(line)

print("Content-Type: text/html; charset=utf-8\n") 
print(f"""
<!DOCTYPE html>
<html lang="ro">
<head>
    <meta charset="UTF-8">
    <title>Confirmare Server</title>
    <style>
        body {{ font-family: Arial, sans-serif; background-color: #f4f4f9; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }}
        .card {{ background: white; padding: 2rem; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); text-align: center; border-top: 5px solid #2c3e50; }}
        h1 {{ color: #2c3e50; }}
        .data {{ color: #e67e22; font-weight: bold; }}
        a {{ display: inline-block; margin-top: 20px; text-decoration: none; color: #3498db; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>✅ Date recepționate!</h1>
        <p>Salut, <span class="data">{nume}</span>!</p>
        <p>Te-ai înscris cu succes la cursul de <span class="data">{curs}</span>.</p>
        <p>Datele tale au fost arhivate pe server în <i>date_utilizatori.txt</i>.</p>
        <a href="../index.html">← Înapoi la formular</a>
    </div>
</body>
</html>
""")