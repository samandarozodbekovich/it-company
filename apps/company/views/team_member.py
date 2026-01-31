from django.contrib import messages
from django.shortcuts import render
from django.views.generic import UpdateView, DeleteView, CreateView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin

from apps.company.models.team_members import TeamMember
from apps.shared.views import ContextMixin
from apps.users.custom_permissions import AdminRequiredMixin


def team_members_view(request):
    team_members = TeamMember.objects.filter(is_active=True).order_by('created_at')
    context = {
        "team_members": team_members
    }
    return render(request, "company/team_members.html", context)


def one_team_member(request, pk):
    team_member = TeamMember.objects.get(id=pk)
    context = {
        "team_member": team_member
    }
    return render(request, "company/team_member_detail.html", context)


class TeamMemberEditView(AdminRequiredMixin, ContextMixin, SuccessMessageMixin, UpdateView):
    model = TeamMember
    fields = ['full_name', 'position', 'bio', 'photo', 'email', 'is_active']
    template_name = 'crud/edit.html'
    success_message = "%(full_name)s has been updated successfully!"
    
    def get_success_url(self):
        return reverse_lazy('company:team_members')  

class TeamMemberDeleteView(AdminRequiredMixin, ContextMixin, DeleteView):
    model = TeamMember
    template_name = 'crud/delete.html'
    success_url = reverse_lazy('company:team_members')
    

class TeamMemberCreateView(AdminRequiredMixin, ContextMixin, SuccessMessageMixin, CreateView):
    model = TeamMember
    fields = ['full_name', 'position', 'bio', 'photo', 'email', 'is_active']
    template_name = 'crud/create.html'
    success_message = "%(full_name)s has been created successfully!"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, self.get_success_message(form.cleaned_data))
        return response

    def get_success_url(self):
        return reverse_lazy('company:team_members')