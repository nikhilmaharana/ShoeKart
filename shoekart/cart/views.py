from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.http import JsonResponse
from products.models import Product
from .cart import Cart
from .forms import CartAddProductForm

def cart_detail(request):
    cart = Cart(request)
    cart_items = cart.get_cart_items()
    
    for item in cart_items:
        item['update_quantity_form'] = CartAddProductForm(
            initial={'quantity': item['quantity'], 'size': item['size'], 'override': True}
        )
    
    return render(request, 'cart/detail.html', {'cart': cart, 'cart_items': cart_items})

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)
    
    if form.is_valid():
        cd = form.cleaned_data
        size = cd['size']
        quantity = cd['quantity']
        
        available_sizes = product.get_available_sizes()
        if available_sizes and not size:
            messages.error(request, 'Please select a size.')
            return redirect('products:product_detail', id=product.id, slug=product.slug)
        
        if size and size not in available_sizes:
            messages.error(request, 'Invalid size selected.')
            return redirect('products:product_detail', id=product.id, slug=product.slug)
        
        cart.add(product=product, quantity=quantity, size=size, override_quantity=cd['override'])
        messages.success(request, f'{product.name} has been added to your cart.')
    
    return redirect('cart:cart_detail')

@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    size = request.POST.get('size')
    
    cart.remove(product, size=size)
    messages.success(request, f'{product.name} has been removed from your cart.')
    
    return redirect('cart:cart_detail')

def cart_update(request):
    cart = Cart(request)
    
    if request.method == 'POST':
        cart_key = request.POST.get('cart_key')
        quantity = int(request.POST.get('quantity', 1))
        
        if cart_key in cart.cart:
            if quantity > 0:
                cart.cart[cart_key]['quantity'] = quantity
                cart.save()
                messages.success(request, 'Cart updated successfully.')
            else:
                del cart.cart[cart_key]
                cart.save()
                messages.success(request, 'Item removed from cart.')
    
    return redirect('cart:cart_detail')

def cart_count(request):
    cart = Cart(request)
    return JsonResponse({'count': len(cart)})
