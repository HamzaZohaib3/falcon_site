# Falcon Solutions Private Limited — Corporate Website (Django)

A full 9-section corporate website built in Django: Home, About Us, Services (+ detail
pages), Solutions, Industries, Portfolio (+ case study detail pages), Our Team, Careers
(with an application form), Blog (+ post detail pages), and Contact (with a working
contact form). Styled in Falcon's blue/white brand with a custom "pennant" motif pulled
from the logo's flag shape, smooth scroll-reveal animations, and full mobile responsiveness.

## Project layout

```
falcon_site/
├── manage.py
├── requirements.txt
├── falcon_project/          # Django project (settings, root urls, wsgi/asgi)
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── core/                    # The main app — this is what you asked for
    ├── views.py             # All page views + sample content data
    ├── urls.py              # All URL routes
    ├── forms.py             # ContactForm + JobApplicationForm
    ├── context_processors.py
    ├── templates/core/
    │   ├── base.html        # Shared navbar + footer + head
    │   ├── home.html
    │   ├── about.html
    │   ├── services.html
    │   ├── service_detail.html
    │   ├── solutions.html
    │   ├── industries.html
    │   ├── portfolio.html
    │   ├── project_detail.html
    │   ├── our_team.html
    │   ├── careers.html
    │   ├── blog.html
    │   ├── blog_detail.html
    │   ├── contact.html
    │   └── partials/icon.html
    └── static/core/
        ├── css/style.css    # Full design system
        ├── js/main.js       # Nav toggle, scroll reveal, counters, back-to-top
        └── images/logo.png  # Your Falcon logo
```

## Running it locally

```bash
cd falcon_site
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** — all 9 nav sections plus detail pages are live.

## What's real vs. placeholder

- **Working out of the box:** navigation, all page layouts, animations, responsive
  design, the Contact form and Careers application form (both validate input, show
  success/error messages, and are ready to wire up to email/DB).
- **Sample content:** services, solutions, industries, portfolio case studies, team
  bios, job listings and blog posts currently live as Python data in `core/views.py`
  (see the `SERVICES`, `SOLUTIONS`, `TEAM`, `JOBS`, `BLOG_POSTS`, etc. lists near the
  top of the file). Replace this text with your real company content, or move it into
  Django models + the admin panel if you want to edit content without touching code.
- **Forms currently show a success message but don't send email or save to a database.**
  Look for the `# TODO` comments in `core/views.py` (`careers` and `contact` views) —
  that's where you'd add `django.core.mail.send_mail(...)` or save to a model.
- **Google Map** on the Contact page is a generic embed centered on Gulberg III,
  Lahore — swap the `src` in `core/templates/core/contact.html` for your real office's
  embed URL from Google Maps.
- **Company details** (email, phone, address, LinkedIn) live in one place:
  `COMPANY_INFO` in `falcon_project/settings.py`. Edit there and it updates everywhere
  (navbar, footer, contact page).

## Design notes

- Brand colors are sampled directly from your logo: primary blue `#1560bd`, deep navy
  `#0a2a4d`/`#071b33`, and a lighter sky-blue accent `#4fa3f7`.
- Fonts: **Space Grotesk** (headings), **Inter** (body text), **IBM Plex Mono** (small
  labels/eyebrows) — loaded from Google Fonts in `base.html`.
- The zig-zag "bunting" divider between sections and the notched card corners are both
  derived from the pennant/flag shape in the Falcon "F" logo, used as a repeating
  signature element instead of a generic gradient or shape.
- All animations respect `prefers-reduced-motion`.

## Next steps you may want

1. Swap sample copy for real company content.
2. Wire up `send_mail()` (or a service like SendGrid) in the Contact/Careers views.
3. Move content into Django models if multiple people will edit it via /admin/.
4. Add `django-storages` if you want uploaded resumes to go to S3 instead of local disk.
5. Set `DEBUG = False`, add a real `SECRET_KEY`, and configure `ALLOWED_HOSTS` before
   deploying to production.
