from django.shortcuts import render, redirect, get_object_or_404
from coffee.models import Coffee
from cart.models import CartItem

def home(request):
    query = request.GET.get('q')

    if query:
        coffees = Coffee.objects.filter(name__icontains=query)
    else:
        coffees = Coffee.objects.all()

    return render(request, 'coffee/home.html', {'coffees': coffees})


def add_to_cart(request, coffee_id):
    coffee = get_object_or_404(Coffee, id=coffee_id)
    cart_item, created = CartItem.objects.get_or_create(coffee=coffee)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('home')


def cart_detail(request):
    cart_items = CartItem.objects.all()
    total = sum(item.subtotal() for item in cart_items)
    return render(request, 'cart/cart_detail.html', {'cart_items': cart_items, 'total': total})
