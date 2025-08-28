from django.shortcuts import render, redirect
from adminapp.models import addplantM

# Create your views here.
def indexF(req):
    plantV = addplantM.objects.all()
    return render(req, "index.html", {'plantV': plantV})

def aboutF(req):
    return render(req, "about.html")

def blogF(req):
    return render(req, "blog.html")

def cartF(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for pid, qty in cart.items():
        product = addplantM.objects.get(id=pid)
        subtotal = int(qty) * int(product.pprice)
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})

def checkoutF(req):
    return render(req, "checkout.html")

def contactF(req):
    return render(req, "contact.html")

def portfolioF(req):
    return render(req, "portfolio.html")

def shopF(req):
    return render(req, "shop.html")

def shopdetailsF(request, id):
    product = addplantM.objects.get(id=id)

    if request.method == 'POST':
        cart = request.session.get('cart', {})

        pid = str(product.id)
        qty = int(request.POST.get('quantity', 1))

        if pid in cart:
            cart[pid] += qty
        else:
            cart[pid] = qty

        request.session['cart'] = cart
        return redirect('cart')

    return render(request, 'shop-details.html', {'product': product})


def single_portfolioF(req):
    return render(req, "single-portfolio.html")

def single_postF(req):
    return render(req, "single-post.html")

def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    pid = str(id)
    if pid in cart:
        del cart[pid]
        request.session['cart'] = cart
    return redirect('cart')

def update_cart_quantity(request, pid):
    if 'cart' in request.session:
        cart = request.session['cart']

        if str(pid) in cart:
            action = request.POST.get('action')
            quantity = int(cart[str(pid)])

            if action == 'increase':
                quantity += 1
            elif action == 'decrease' and quantity > 1:
                quantity -= 1

            cart[str(pid)] = quantity
            request.session['cart'] = cart

    return redirect('/cart/')

def cartF(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    cart_count = 0

    for pid, qty in cart.items():
        try:
            product = addplantM.objects.get(id=pid)
        except addplantM.DoesNotExist:
            continue
        qty = int(qty)
        subtotal = qty * int(product.pprice)
        total += subtotal
        cart_count += qty
        cart_items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    context = {
        'cart_items': cart_items,
        'total': total,
        'cart_count': cart_count,
        'is_empty': len(cart_items) == 0,
    }
    return render(request, 'cart.html', context)

