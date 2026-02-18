from django.urls import path
from .views import TicketViewSet

urlpatterns = [
    path('tickets/', TicketViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('tickets/<int:pk>/', TicketViewSet.as_view({'patch': 'partial_update'})),
    path('tickets/stats/', TicketViewSet.as_view({'get': 'stats'})),
    path('tickets/classify/', TicketViewSet.as_view({'post': 'classify'})),
]