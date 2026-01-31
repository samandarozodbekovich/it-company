from django.shortcuts import render

# Create your views here.

class ContextMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['model_name'] = self.model._meta.verbose_name.title()
        context['model_name_lower'] = self.model._meta.model_name
        return context