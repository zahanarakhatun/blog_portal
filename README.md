# BlogPortal

A full-featured blog application built with **Django**, **Bootstrap 5**, and **SQLite**, supporting custom user authentication, full post CRUD operations, image uploads, search, comments, and a persistent Dark/Light theme toggle.

## Features

- **Custom User Authentication:** User registration, login, and logout powered by a custom `AbstractUser` model.
- **Post CRUD:** Authenticated users can create, read, update, and delete blog posts, with ownership checks so only the author can edit or delete their own posts.
- **Image Uploads:** Attach cover/featured images to blog posts using `Pillow` and Django's media file handling.
- **Search:** Search posts by title or content directly from the navigation bar.
- **Comments:** View comments on post detail pages and add new comments when logged in.
- **Dark / Light Theme Toggle:** Switch between light and dark modes with state saved in `localStorage`.
- **Modular Template Structure:** Shared `base.html`, `nav.html`, and `footer.html` under `templates/master/` alongside page templates in `templates/blog/`.

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML5, Bootstrap 5, JavaScript
- **Database:** SQLite
- **Media Handling:** Pillow

## Project Structure

```text
blog_portal/
├── blog/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── config/
│   ├── settings.py
│   └── urls.py
├── templates/
│   ├── master/
│   │   ├── base.html
│   │   ├── nav.html
│   │   └── footer.html
│   └── blog/
│       ├── login.html
│       ├── register.html
│       ├── post_list.html
│       ├── post_detail.html
│       └── post_form.html
├── .gitignore
├── manage.py
└── README.md
