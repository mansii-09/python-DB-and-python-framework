files = [
    "manage.py",
    "stayfinder_project/settings.py",
    "stayfinder_project/urls.py",
    "stayfinder_project/wsgi.py",
    "stayfinder_project/asgi.py",
    "stayfinder_project/models.py"
]

for file in files:
    try:
        with open(file, "r") as f:
            lines = f.readlines()
            print(file, ":", len(lines), "lines")

    except FileNotFoundError:
        print(file, ": MISSING")