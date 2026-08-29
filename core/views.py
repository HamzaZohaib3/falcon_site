from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactForm, JobApplicationForm

# ---------------------------------------------------------------------------
# Static content "database". In a production build this would move to
# Django models (see core/models.py placeholder), but plain data structures
# keep this template pack easy to read, edit and ship on day one.
# ---------------------------------------------------------------------------

SERVICES = [
    {
        "slug": "software-development",
        "icon": "code",
        "title": "Custom Software Development",
        "summary": "Bespoke web and desktop platforms engineered around your workflow, not the other way around.",
        "detail": "We design, build and maintain scalable software using modern stacks (Python/Django, "
                   "Node.js, .NET) with clean architecture, CI/CD pipelines and cloud-native deployment "
                   "from day one.",
        "points": ["Discovery & solution architecture", "Agile sprints with weekly demos",
                   "Cloud-native deployment (AWS/Azure)", "Long-term maintenance & SLAs"],
    },
    {
        "slug": "web-development",
        "icon": "globe",
        "title": "Web Development",
        "summary": "Fast, secure, SEO-ready websites and web apps built to convert visitors into customers.",
        "detail": "From corporate sites to complex SaaS dashboards, our front-end and back-end teams "
                   "deliver pixel-perfect, responsive experiences on Django, React and Next.js.",
        "points": ["Responsive, accessible UI", "Headless CMS integration", "Performance & Core Web Vitals",
                   "API-first back ends"],
    },
    {
        "slug": "mobile-app-development",
        "icon": "device",
        "title": "Mobile App Development",
        "summary": "Native and cross-platform apps for iOS and Android with a shared design system.",
        "detail": "We ship Flutter and React Native apps that share a single codebase without "
                   "compromising on native performance or platform-specific polish.",
        "points": ["Flutter & React Native", "Offline-first architecture", "App Store & Play Store launch",
                   "Post-launch analytics"],
    },
    {
        "slug": "sqa-manual-testing",
        "icon": "shield",
        "title": "Software Quality Assurance",
        "summary": "Manual and exploratory testing that catches what scripts miss before your users do.",
        "detail": "Our QA engineers build test plans mapped to real user journeys, running functional, "
                   "regression, UAT and accessibility passes across every release.",
        "points": ["Test strategy & case design", "Cross-browser/device coverage", "Bug triage & reporting",
                   "Release sign-off"],
    },
    {
        "slug": "automation-testing",
        "icon": "gear",
        "title": "Automation Testing",
        "summary": "Automated regression suites that shrink your release cycle from days to minutes.",
        "detail": "We build Selenium, Playwright and Cypress frameworks wired into your CI pipeline, "
                   "so every merge is validated automatically.",
        "points": ["Selenium / Playwright / Cypress", "CI/CD pipeline integration", "API test automation",
                   "Performance & load testing"],
    },
    {
        "slug": "cloud-devops",
        "icon": "cloud",
        "title": "Cloud & DevOps",
        "summary": "Infrastructure-as-code, monitoring and deployment pipelines that scale with you.",
        "detail": "We architect resilient cloud environments on AWS and Azure, automate deployments "
                   "and keep systems observable around the clock.",
        "points": ["Infrastructure as code (Terraform)", "Kubernetes & containers", "24/7 monitoring",
                   "Cost optimization"],
    },
    {
        "slug": "ui-ux-design",
        "icon": "pen",
        "title": "UI/UX Design",
        "summary": "Research-driven interface design that makes complex products feel effortless.",
        "detail": "From wireframes to hi-fi prototypes, our designers validate every decision with real "
                   "users before a single line of code is written.",
        "points": ["User research & journey mapping", "Wireframes & prototypes", "Design systems",
                   "Usability testing"],
    },
]

SOLUTIONS = [
    {
        "name": "FalconERP",
        "tagline": "Unified operations for growing enterprises",
        "description": "A modular ERP suite covering finance, HR, inventory and procurement, "
                        "built to replace spreadsheets with real-time visibility.",
        "features": ["Real-time financial dashboards", "Role-based access control",
                     "Payroll & HR automation", "Custom reporting engine"],
    },
    {
        "name": "FalconCRM",
        "tagline": "Sell, support and retain from one workspace",
        "description": "A lightweight CRM that keeps sales pipelines, support tickets and "
                        "client communication in a single, searchable timeline.",
        "features": ["Pipeline & deal tracking", "Email & WhatsApp integration",
                     "Automated follow-up reminders", "Team performance analytics"],
    },
    {
        "name": "FalconPay",
        "tagline": "Payments infrastructure for regional fintechs",
        "description": "A PCI-aware payments gateway wrapper that lets fintech and e-commerce "
                        "clients accept local and international payments securely.",
        "features": ["Multi-gateway routing", "Fraud detection rules", "Settlement reporting",
                     "Developer-friendly REST API"],
    },
]

INDUSTRIES = [
    {"name": "Healthcare", "icon": "pulse",
     "description": "HIPAA-aware patient portals, EMR integrations and telehealth platforms."},
    {"name": "FinTech", "icon": "coin",
     "description": "Secure payment flows, digital wallets and regulatory-compliant lending platforms."},
    {"name": "E-commerce & Retail", "icon": "cart",
     "description": "Storefronts, inventory systems and personalization engines that scale with demand."},
    {"name": "Education", "icon": "cap",
     "description": "LMS platforms, virtual classrooms and student information systems."},
    {"name": "Logistics & Supply Chain", "icon": "truck",
     "description": "Fleet tracking, warehouse management and route optimization tools."},
    {"name": "Real Estate", "icon": "building",
     "description": "Property listing portals, CRM pipelines and virtual tour integrations."},
]

PORTFOLIO = [
    {
        "slug": "meditrack-ehr",
        "client": "Regional Hospital Network",
        "industry": "Healthcare",
        "title": "MediTrack EHR Modernization",
        "problem": "A 6-hospital network was running patient records on a legacy desktop system "
                    "with no cross-branch visibility.",
        "solution": "We rebuilt the platform as a cloud-based EHR with real-time sync, role-based "
                     "access and a redesigned clinician workflow.",
        "results": ["42% faster patient check-in", "Zero record-sync incidents in 12 months",
                    "6 branches unified on one system"],
    },
    {
        "slug": "paylynk-wallet",
        "client": "PayLynk Financial Services",
        "industry": "FinTech",
        "title": "PayLynk Digital Wallet",
        "problem": "PayLynk needed a compliant, scalable wallet app ahead of a regional launch "
                    "with an 8-week deadline.",
        "solution": "Our team delivered a Flutter wallet app backed by a Django API, with "
                     "biometric auth and real-time fraud scoring.",
        "results": ["Launched on time across 3 markets", "99.95% uptime since launch",
                    "120K downloads in first quarter"],
    },
    {
        "slug": "urbancart-marketplace",
        "client": "UrbanCart",
        "industry": "E-commerce",
        "title": "UrbanCart Marketplace Rebuild",
        "problem": "UrbanCart's storefront couldn't handle flash-sale traffic and had a "
                    "checkout abandonment rate above 60%.",
        "solution": "We re-architected the storefront on a headless stack with edge caching "
                     "and a streamlined 2-step checkout.",
        "results": ["Checkout abandonment down to 28%", "Handled 5x traffic during peak sale",
                    "1.8s average page load"],
    },
]

TEAM = [
    {"name": "Ayesha Khan", "role": "Chief Executive Officer",
     "bio": "15+ years scaling technology teams across Pakistan, MENA and the US."},
    {"name": "Bilal Ahmed", "role": "Chief Technology Officer",
     "bio": "Leads architecture and engineering standards across every Falcon delivery team."},
    {"name": "Sana Riaz", "role": "Head of Quality Assurance",
     "bio": "Built Falcon's automation-first QA practice from the ground up."},
    {"name": "Usman Tariq", "role": "Head of Design",
     "bio": "Oversees UI/UX strategy and the Falcon design system."},
    {"name": "Hassan Raza", "role": "Lead Software Engineer",
     "bio": "Full-stack lead specializing in Django and distributed systems."},
    {"name": "Mahnoor Aslam", "role": "Project Delivery Manager",
     "bio": "Keeps every client engagement on time, on scope and on budget."},
]

JOBS = [
    {"id": 1, "title": "Senior Django Developer", "department": "Engineering",
     "location": "Lahore (Hybrid)", "type": "Full-time",
     "description": "Own back-end architecture for client projects built on Django and DRF."},
    {"id": 2, "title": "QA Automation Engineer", "department": "Quality Assurance",
     "location": "Lahore (On-site)", "type": "Full-time",
     "description": "Build and maintain Selenium/Playwright suites integrated into CI pipelines."},
    {"id": 3, "title": "UI/UX Designer", "department": "Design",
     "location": "Remote", "type": "Full-time",
     "description": "Design end-to-end product experiences from research through hi-fi prototypes."},
    {"id": 4, "title": "Business Development Executive", "department": "Sales",
     "location": "Lahore (On-site)", "type": "Full-time",
     "description": "Drive new client acquisition across FinTech, healthcare and retail verticals."},
]

BLOG_POSTS = [
    {
        "slug": "why-django-for-enterprise",
        "title": "Why We Still Choose Django for Enterprise Backends in 2026",
        "category": "Engineering",
        "excerpt": "Batteries-included frameworks age well when the batteries are this good. "
                    "Here's our take on Django's staying power for serious back ends.",
        "date": "August 12, 2026",
    },
    {
        "slug": "automation-testing-roi",
        "title": "Measuring the ROI of Automation Testing",
        "category": "Quality Assurance",
        "excerpt": "A practical framework for deciding which test cases are worth automating "
                    "and which aren't.",
        "date": "July 28, 2026",
    },
    {
        "slug": "designing-for-fintech-trust",
        "title": "Designing for Trust: UX Lessons from FinTech Products",
        "category": "Design",
        "excerpt": "Small interface decisions that make or break user confidence in a payments product.",
        "date": "July 9, 2026",
    },
]


def _service_lookup(slug):
    return next((s for s in SERVICES if s["slug"] == slug), None)


def _post_lookup(slug):
    return next((p for p in BLOG_POSTS if p["slug"] == slug), None)


def _project_lookup(slug):
    return next((p for p in PORTFOLIO if p["slug"] == slug), None)


def home(request):
    context = {
        "active": "home",
        "services": SERVICES[:6],
        "industries": INDUSTRIES,
        "projects": PORTFOLIO[:3],
        "stats": [
            {"value": "120+", "label": "Projects Delivered"},
            {"value": "45+", "label": "Engineers & QA Specialists"},
            {"value": "8", "label": "Industries Served"},
            {"value": "98%", "label": "Client Retention"},
        ],
    }
    return render(request, "core/home.html", context)


def about(request):
    return render(request, "core/about.html", {"active": "about", "team": TEAM[:3]})


def services(request):
    return render(request, "core/services.html", {"active": "services", "services": SERVICES})


def service_detail(request, slug):
    service = _service_lookup(slug)
    if not service:
        return redirect("core:services")
    related = [s for s in SERVICES if s["slug"] != slug][:3]
    return render(
        request, "core/service_detail.html",
        {"active": "services", "service": service, "related": related},
    )


def solutions(request):
    return render(request, "core/solutions.html", {"active": "solutions", "solutions": SOLUTIONS})


def industries(request):
    return render(request, "core/industries.html", {"active": "industries", "industries": INDUSTRIES})


def portfolio(request):
    return render(request, "core/portfolio.html", {"active": "portfolio", "projects": PORTFOLIO})


def project_detail(request, slug):
    project = _project_lookup(slug)
    if not project:
        return redirect("core:portfolio")
    return render(request, "core/project_detail.html", {"active": "portfolio", "project": project})


def our_team(request):
    return render(request, "core/our_team.html", {"active": "about", "team": TEAM})


def careers(request):
    if request.method == "POST":
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            # TODO: persist to DB / send notification email to HR.
            messages.success(
                request,
                "Thanks for applying! Our talent team will review your application and get back to you soon.",
            )
            return redirect("core:careers")
    else:
        form = JobApplicationForm()
    return render(request, "core/careers.html", {"active": "careers", "jobs": JOBS, "form": form})


def blog(request):
    return render(request, "core/blog.html", {"active": "blog", "posts": BLOG_POSTS})


def blog_detail(request, slug):
    post = _post_lookup(slug)
    if not post:
        return redirect("core:blog")
    related = [p for p in BLOG_POSTS if p["slug"] != slug][:2]
    return render(request, "core/blog_detail.html", {"active": "blog", "post": post, "related": related})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # TODO: send email via configured backend / save to DB.
            messages.success(request, "Message sent! A Falcon representative will reach out within one business day.")
            return redirect("core:contact")
    else:
        form = ContactForm()
    return render(request, "core/contact.html", {"active": "contact", "form": form})
