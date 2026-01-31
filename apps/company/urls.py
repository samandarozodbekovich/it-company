from django.urls import path

from apps.company.views.portfolio import portfolio_detail, portfolio,\
    PortfolioDeleteView, PortfolioEditView, PortfolioCreateView
from apps.company.views.team_member import  one_team_member, team_members_view,\
    TeamMemberDeleteView, TeamMemberEditView, TeamMemberCreateView

app_name = 'company' 

urlpatterns = [
    path('team/', team_members_view, name='team_members'),
    path('team/create/', TeamMemberCreateView.as_view(), name='create_team_member'),
    path('team/<int:pk>/edit/', TeamMemberEditView.as_view(), name='team_member_edit'),
    path('team/<int:pk>/delete/', TeamMemberDeleteView.as_view(), name='team_member_delete'),
    path('team/<int:pk>/', one_team_member, name='one_team_member'),
    
    # =============== PORTFOLIO ===============
    path('portfolio/', portfolio, name='portfolio'),
    path('portfolio/<int:pk>/', portfolio_detail, name='portfolio_detail'),
    path('portfolio/create/', PortfolioCreateView.as_view(), name='portfolio_create'),
    path('portfolio/<int:pk>/edit/', PortfolioEditView.as_view(), name='portfolio_edit'),
    path('portfolio/<int:pk>/delete/', PortfolioDeleteView.as_view(), name='portfolio_delete'),
]
