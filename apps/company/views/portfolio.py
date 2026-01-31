from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import UpdateView, DeleteView, CreateView
from django.shortcuts import redirect, render
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from apps.company.models.portfolio import Portfolio
from apps.feedbacks.forms import ReviewForm
from apps.feedbacks.models.reviews import Review
from apps.shared.views import ContextMixin
from apps.users.custom_permissions import AdminRequiredMixin


def portfolio(request):
    portfolios = Portfolio.objects.all()
    context = {
        "portfolios": portfolios
    }
    return render(request, "company/portfolio.html", context)


@login_required
def portfolio_detail(request, pk):
    portfolio = get_object_or_404(Portfolio, pk=pk)
    reviews = portfolio.reviews.select_related('user').filter(active=True)

    user_review = Review.objects.filter(
        portfolio=portfolio,
        user=request.user
    ).first()
    
    if request.method == 'POST':
        
        if user_review:
            form = ReviewForm(request.POST, instance=user_review)
            if form.is_valid():
                form.save()
                messages.success(request, "Sizning review yangilandi.")
                return redirect('company:portfolio_detail', pk=portfolio.pk)
        
        else:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.portfolio = portfolio
                review.user = request.user
                review.save()
                messages.success(request, "Review muvaffaqiyatli qo‘shildi.")
                return redirect('company:portfolio_detail', pk=portfolio.pk)
    else:
       form = ReviewForm()

    context = {
            'portfolio': portfolio,
            'reviews': reviews,
            'form': form,
            'user_review': user_review
        }
    return render(request, 'company/portfolio_detail.html', context)


class PortfolioEditView(AdminRequiredMixin, ContextMixin, SuccessMessageMixin, UpdateView):
    model = Portfolio
    fields = ['title', 'description', 'client_name', 'project_url']
    template_name = 'crud/edit.html'
    success_message = "%(title)s has been updated successfully!"
    
    def get_success_url(self):
        return reverse_lazy('company:portfolio')


class PortfolioDeleteView(AdminRequiredMixin, ContextMixin, DeleteView):
    model = Portfolio
    template_name = 'crud/delete.html'
    success_url = reverse_lazy('company:portfolio')


class PortfolioCreateView(AdminRequiredMixin, ContextMixin, CreateView):
    model = Portfolio
    fields = ['title', 'description', 'client_name', 'project_url']
    template_name = 'crud/create.html'
    success_url = reverse_lazy('company:portfolio')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"{form.instance.title} has been created successfully!")
        return response