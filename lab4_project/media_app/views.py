from django.shortcuts import render, get_object_or_404
from .models import Category, Product, Review
from django.db.models import Q, Avg, Count, Min, Max

def product_list(request):
    # Get all products
    products = Product.objects.all()

    # Example of filtering
    category_filter = request.GET.get('category')
    if category_filter:
        products = products.filter(category__name=category_filter)

    # Example of Q objects for complex queries
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Example of ordering
    sort_by = request.GET.get('sort', 'name')
    if sort_by in ['name', 'price', '-price', 'created_at']:
        products = products.order_by(sort_by)

    # Example of aggregation
    categories = Category.objects.annotate(
        product_count=Count('products'),
        min_price=Min('products__price'),
        max_price=Max('products__price'),
        avg_rating=Avg('products__reviews__rating')
    )

    context = {
        'products': products,
        'categories': Category.objects.all(),
        'category_stats': categories,
    }
    return render(request, 'media_app/product_list.html', context)

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    # Example of related objects
    reviews = product.reviews.filter(approved=True)

    # Example of aggregation for a single product
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    context = {
        'product': product,
        'reviews': reviews,
        'avg_rating': avg_rating,
    }
    return render(request, 'media_app/product_detail.html', context)
