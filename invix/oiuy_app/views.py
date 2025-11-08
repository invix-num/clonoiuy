from django.urls import reverse_lazy

from .models import Category, Product
from django.views.generic import ListView, CreateView
from .forms import ProductForm



class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'categories'
    template_name = 'category_list.html'

class ProductListView(ListView):
    queryset = Product.objects.all()
    context_object_name = 'products'
    template_name = 'product_list.html'

class ProductCreateView(CreateView):
    form_class = ProductForm
    template_name = 'product_create.html'
    success_url = reverse_lazy('product_list')

