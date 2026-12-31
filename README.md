# 🐾 PetRescue — Lost, Found & Pet Adoption Platform

A full-stack Django web application that helps users report found animals, search for missing pets, submit adoption requests, and support animal welfare through donations.

🔗 **Live Demo:** [https://Debiprasadf1.pythonanywhere.com](https://Debiprasadf1.pythonanywhere.com)

---

## ✨ Key Features

- **Lost & Found Pet Listings:** Report found animals or post missing pets with photos, breed, color, and details.
- **Search & Discovery:** Browse and filter available listings to help reunite missing pets with their owners.
- **User Profiles & Authentication:** Secure registration, login, and profile management.
- **Adoption / Rescue Requests:** Submit requests with contact details and messages, with built-in request status tracking.
- **Donations:** Integrated Razorpay payment flow to support rescue operations.
- **Admin Dashboard:** Manage pets, user profiles, requests, and donations through Django Admin.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.10, Django 5
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite (deployed on PythonAnywhere) / MySQL (local development)
- **Payments:** Razorpay API
- **Media & Config:** Pillow, `python-dotenv`
- **Hosting:** PythonAnywhere

---

## 📂 Project Structure

```text
PetRescue-/
├── main/                 # Core app (models, views, URLs, migrations)
│   ├── models.py         # Pet, Profile, Request, Donation models
│   ├── views.py          # Business logic, auth, requests & payments
│   └── urls.py           # App-level routes
├── petrescue/            # Django project configuration
│   ├── settings.py       # Env config, static/media roots, ALLOWED_HOSTS
│   └── urls.py           # Root URL routing
├── static/               # CSS, JS, and static assets
├── media/                # User-uploaded pet images
├── manage.py
└── requirements.txt