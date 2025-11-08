from django.urls import path
from .views import CategoryListView, ProductListView, ProductCreateView

urlpatterns = [
    path('category/', CategoryListView.as_view(), name='category_list'),
    path('', ProductListView.as_view(), name='product_list'),
    path('create/', ProductCreateView.as_view(), name='product_create'),
]


