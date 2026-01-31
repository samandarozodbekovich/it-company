
from django.shortcuts import redirect
from django.views.generic import TemplateView

from apps.feedbacks.forms import ContactForm


class ContactPageView(TemplateView):
    template_name = 'home.html'
    
    def get(self, request, *args, **kwargs):
        form = ContactForm()
        return self.render_to_response({'form': form})
    
    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:home')
        else:
            print(form.errors)  
        return self.render_to_response({'form': form})
    
