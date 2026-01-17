from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from .models import Category, Product, Brand
from django.contrib.auth.decorators import login_required
from .forms_product_create import ProductCreateForm, ProductImageForm
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt

def home(request):
    featured_products = Product.objects.filter(available=True)[:8]
    categories = Category.objects.all()[:6]
    new_arrivals = Product.objects.filter(available=True).order_by('-created')[:4]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'new_arrivals': new_arrivals,
    }
    return render(request, 'products/home.html', context)

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    brands = Brand.objects.all()
    products = Product.objects.filter(available=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    brand_filter = request.GET.get('brand')
    if brand_filter:
        products = products.filter(brand__slug=brand_filter)
    
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    gender = request.GET.get('gender')
    if gender:
        products = products.filter(gender=gender)
    
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) |
            Q(brand__name__icontains=query)
        )
    
    sort_by = request.GET.get('sort', 'name')
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created')
    else:
        products = products.order_by('name')
    
    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    
    context = {
        'category': category,
        'categories': categories,
        'brands': brands,
        'products': products,
        'query': query,
        'current_filters': {
            'brand': brand_filter,
            'min_price': min_price,
            'max_price': max_price,
            'gender': gender,
            'sort': sort_by,
        }
    }
    return render(request, 'products/list.html', context)

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    related_products = Product.objects.filter(
        category=product.category, available=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/detail.html', context)

def search(request):
    query = request.GET.get('q')
    products = []
    
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) |
            Q(brand__name__icontains=query) |
            Q(category__name__icontains=query),
            available=True
        )
    
    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    
    context = {
        'products': products,
        'query': query,
    }
    return render(request, 'products/search.html', context)

# --- Added for About and Contact Pages ---

# --- User Product Listing and Creation ---
@login_required
def my_listings(request):
    products = Product.objects.filter(seller=request.user)
    return render(request, 'products/my_listings.html', {'products': products})

@login_required
def product_create(request):
    from .models import ProductImage
    ImageFormSet = modelformset_factory(ProductImage, form=ProductImageForm, extra=3, max_num=5)
    from .models import ProductImage
    if request.method == 'POST':
        form = ProductCreateForm(request.POST)
        formset = ImageFormSet(request.POST, request.FILES, queryset=ProductImage.objects.none())
        if form.is_valid() and formset.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            for image_form in formset:
                if image_form.cleaned_data:
                    image = image_form.save(commit=False)
                    image.product = product
                    image.save()
            return redirect('products:my_listings')
    else:
        form = ProductCreateForm()
        formset = ImageFormSet(queryset=ProductImage.objects.none())
    return render(request, 'products/product_form.html', {'form': form, 'formset': formset})

def about(request):
    return render(request, 'about.html')

@csrf_exempt
def contact(request):
    if request.method == 'POST':
        # You can add email sending or saving logic here
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # For now, just show a success message
        return render(request, 'contact.html', {'success': True, 'name': name})
    return render(request, 'contact.html')
