from django.urls import path
from . import views


urlpatterns = [
    path("add/", views.add_product),
    path("view/", views.view_products),
    path("view-one/", views.view_one_product),
    path("update/", views.update_product),
    path("delete/", views.delete_product),
]
