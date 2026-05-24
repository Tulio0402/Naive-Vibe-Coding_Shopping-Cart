# shop/cart.py 的完整修正版

from decimal import Decimal
from django.conf import settings
from .models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart
        self.coupon_code = self.session.get('coupon_code', None)

    def add(self, product, quantity=1):
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {'quantity': 0, 'price': str(product.price)}
        self.cart[product_id]['quantity'] += quantity
        self.save()

    def save(self):
        self.session.modified = True

    def remove(self, product):
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def clear(self):
        del self.session[settings.CART_SESSION_ID]
        if 'coupon_code' in self.session:
            del self.session['coupon_code']
        self.save()

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        for product in products:
            cart[str(product.id)]['product'] = product

        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def get_subtotal_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def get_discount(self):
        if self.coupon_code == 'SAVE20':
            return self.get_subtotal_price() * Decimal('0.20')
        return Decimal('0')

    def get_shipping_fee(self):
        subtotal = self.get_subtotal_price()
        if subtotal == 0 or subtotal >= 1000:
            return Decimal('0')
        return Decimal('100')

    # --- 新增這個函式來解決錯誤 ---
    def get_amount_to_free_shipping(self):
        subtotal = self.get_subtotal_price()
        if subtotal < 1000:
            return 1000 - subtotal
        return 0

    def get_total_price(self):
        return self.get_subtotal_price() - self.get_discount() + self.get_shipping_fee()