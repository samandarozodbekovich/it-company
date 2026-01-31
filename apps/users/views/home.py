from django.views.generic import TemplateView
from django.shortcuts import render

from apps.company.models.team_members import TeamMember
from apps.services.models.service import Service
from apps.company.models.portfolio import Portfolio
from apps.feedbacks.forms import ContactForm
from apps.services.models.service_category import ServiceCategory

class HomePageView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["team_members"] = TeamMember.objects.filter(
            is_active=True
        ).order_by("created_at")[:3]

        context["portfolios"] = Portfolio.objects.all().order_by("-created_at")[:3]

        # ASOSIY JOY
        context["service_categories"] = ServiceCategory.objects.prefetch_related(
            "services"
        )

        context["contact_form"] = ContactForm()
        return context