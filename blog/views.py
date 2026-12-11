from django.shortcuts import render, get_object_or_404
from .models import Category, Post, Product


def product_list(request):
    cari = request.GET.get('cari', '')
    urut = request.GET.get('urut', '')

    products = Product.objects.all()
    if cari:
        products = products.filter(name__icontains=cari)

    if urut == 'harga_asc':
        products = products.order_by('price')
    elif urut == 'harga_desc':
        products = products.order_by('-price')
    else:
        products = products.order_by('-created_at')

    context = {
        'products': products,
        'total': Product.objects.count(),
        'cari': cari,
        'urut': urut,
    }
    return render(request, 'blog/product_list.html', context)


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'blog/product_detail.html', {'product': product})


def post_list(request):
    cari = request.GET.get('cari', '')
    kat = request.GET.get('kategori', '')

    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    if cari:
        posts = posts.filter(title__icontains=cari)
    if kat:
        posts = posts.filter(category__slug=kat)

    context = {
        'posts': posts,
        'categories': Category.objects.all(),
        'total': Post.objects.filter(is_published=True).count(),
        'cari': cari,
        'kat': kat,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, id):
    post = get_object_or_404(Post, id=id, is_published=True)
    return render(request, 'blog/post_detail.html', {'post': post})


def about(request):
    return render(request, 'blog/about.html')
