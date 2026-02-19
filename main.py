1. pip install django
2. pip install djangorestframework
3. django-admin startproject mysite
4. cd mysite
5. python manage.py startapp lalafo_app
6. settings.py
    .env
    pip install python-dotenv
    pip install Pillow
7. models.py
8. python manage.py makemigrations & migrate
9. admin.py
10. python manage.py createsuperuser
11. language: django-modeltranslation -> ky, en, ru
12. serializers.py -> json
13. views.py -> CRUD

    client -> post -> CREATE
    client -> get -> READ
    client -> put/patch -> UPDATE
    client -> delete -> DELETE

14. расширение -> serializers.py
16. filter: search, ordering, filters.py
17. pagination -> нагрузка/куч келбеш учун
18. swagger - (авто документация) -> backend + frontend
19. authorization -> django-allauth(Google-GitHub)
20. permission
21. pip freeze > requirements.txt
22. project -> GitHub




