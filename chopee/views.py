from django.shortcuts import render, redirect
from .models import Product
# Create your views here.
def home(req):
    return render(req, 'chopee/home.html')

def product_create(req):
    if req.method == 'GET':
        print('NO CREATION')
        return render(req, 'chopee/product/create.html')
    elif req.method == 'POST':
        print('CREATING')
        p = Product(    
            brand=req.POST.get('brand'),
            name=req.POST.get('name'),
            price=req.POST.get('price'),
            year=req.POST.get('year')
        )
        p.save()
        return render(req, 'chopee/product/create.html')

def product_retrieve(req):
    return render(req, 'chopee/product/retrieve.html')

def product_update(req):
    return render(req, 'chopee/product/update.html')

def product_delete(req, id):
    if req.method == 'POST':
        Product.objects.filter(id=id).delete()
        return redirect('/product/list')
    return render(req, 'chopee/product/delete.html')

def product_list(req):
    context = {}
    context['object_list'] = Product.objects.all()
    return render(req, 'chopee/product/list.html', context)