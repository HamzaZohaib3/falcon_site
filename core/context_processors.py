from django.conf import settings


def company_info(request):
    return {"company": settings.COMPANY_INFO}
