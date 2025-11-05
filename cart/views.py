from django.shortcuts import render, get_object_or_404, redirect
from coffee.models import Coffee
from .models import CartItem

def add_to_cart(request, coffee_id):
    coffee = get_object_or_404(Coffee, id=coffee_id)
    cart_item, created = CartItem.objects.get_or_create(coffee=coffee)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')

def cart_detail(request):
    cart_items = CartItem.objects.all()
    total = sum(item.subtotal() for item in cart_items)
    return render(request, 'cart/cart_detail.html', {'cart_items': cart_items, 'total': total})

def remove_from_cart(request, coffee_id):
    cart_item = get_object_or_404(CartItem, coffee_id=coffee_id)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart_detail')