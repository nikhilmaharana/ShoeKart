from decimal import Decimal
from django.conf import settings
from products.models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart
    
    def add(self, product, quantity=1, size=None, override_quantity=False):
        product_id = str(product.id)
        cart_key = f"{product_id}_{size}" if size else product_id
        
        if cart_key not in self.cart:
            self.cart[cart_key] = {
                'product_id': product_id,
                'quantity': 0,
                'price': str(product.price),
                'size': size
            }
        
        if override_quantity:
            self.cart[cart_key]['quantity'] = quantity
        else:
            self.cart[cart_key]['quantity'] += quantity
        
        self.save()
    
    def save(self):
        self.session.modified = True
    
    def remove(self, product, size=None):
        product_id = str(product.id)
        cart_key = f"{product_id}_{size}" if size else product_id
        
        if cart_key in self.cart:
            del self.cart[cart_key]
            self.save()
    
    def __iter__(self):
        product_ids = [item['product_id'] for item in self.cart.values()]
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        
        for product in products:
            for key, item in cart.items():
                if item['product_id'] == str(product.id):
                    item['product'] = product
                    item['price'] = Decimal(item['price'])
                    item['total_price'] = item['price'] * item['quantity']
                    yield item
    
    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())
    
    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())
    
    def clear(self):
        del self.session[settings.CART_SESSION_ID]
        self.save()
    
    def get_cart_items(self):
        product_ids = [item['product_id'] for item in self.cart.values()]
        products = Product.objects.filter(id__in=product_ids)
        cart_items = []
        
        for key, item in self.cart.items():
            product = products.get(id=item['product_id'])
            cart_items.append({
                'key': key,
                'product': product,
                'quantity': item['quantity'],
                'size': item['size'],
                'price': Decimal(item['price']),
                'total_price': Decimal(item['price']) * item['quantity']
            })
        
        return cart_items
