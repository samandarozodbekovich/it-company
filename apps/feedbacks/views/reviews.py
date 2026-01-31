from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import DeleteView

from apps.feedbacks.models.reviews import Review
from apps.shared.views import ContextMixin


class ReviewDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    ContextMixin,
    DeleteView
):
    model = Review
    template_name = 'crud/delete.html'

    def test_func(self):
        review = self.get_object()
        return review.user and review.user == self.request.user

    def get_success_url(self):
        return reverse_lazy(
            'company:portfolio_detail',
            kwargs={'pk': self.object.portfolio.pk}
        )

    