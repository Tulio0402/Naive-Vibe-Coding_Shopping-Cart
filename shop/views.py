from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product
from .cart import Cart

# 1. 商品列表
def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})

# 2. 商品細節
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'shop/product_detail.html', {'product': product})

# 3. 加入購物車
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    messages.success(request, f"{product.name} 已加入購物車！")
    return redirect('cart_detail')

# 4. 從購物車移除
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f"{product.name} 已從購物車移除。")
    return redirect('cart_detail')

# 5. 購物車頁面
def cart_detail(request):
    cart = Cart(request)
    return render(request, 'shop/cart_detail.html', {'cart': cart})

# 6. 套用折扣碼
def cart_apply_coupon(request):
    if request.method == 'POST':
        code = request.POST.get('coupon_code')
        if code == 'SAVE20':
            request.session['coupon_code'] = 'SAVE20'
            messages.success(request, "成功套用折扣碼 SAVE20 (8折)！")
        else:
            request.session['coupon_code'] = None
            messages.error(request, "無效的折扣碼。")
    return redirect('cart_detail')

# 7. 清空購物車
def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    messages.warning(request, "購物車已清空。")
    return redirect('product_list')