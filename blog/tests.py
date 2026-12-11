from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Category, Post, Product, Order


class CatalogAndBlogTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='admin', password='pw')
        self.cat = Category.objects.create(name='Kampus', slug='kampus')
        self.post = Post.objects.create(
            title='Info Praktikum P10',
            slug='info-praktikum-p10',
            content='Materi Django MVT',
            category=self.cat,
            author=self.user,
            is_published=True,
        )
        self.p1 = Product.objects.create(
            name='Keyboard Mekanikal',
            slug='keyboard-mekanikal',
            price=450000,
            stock=10,
            description='Keyboard switch biru',
        )
        self.p2 = Product.objects.create(
            name='Mouse Wireless',
            slug='mouse-wireless',
            price=150000,
            stock=25,
            description='Mouse ergonomis',
        )
        self.order = Order.objects.create(
            product=self.p1,
            quantity=2,
            customer='Budi',
        )

    def test_order_total_price(self):
        self.assertEqual(self.order.total_price(), 900000)

    def test_product_views(self):
        res_home = self.client.get(reverse('home'))
        self.assertEqual(res_home.status_code, 200)
        self.assertContains(res_home, 'Keyboard Mekanikal')

        res_search = self.client.get(reverse('home'), {'cari': 'Mouse'})
        self.assertContains(res_search, 'Mouse Wireless')
        self.assertNotContains(res_search, 'Keyboard Mekanikal')

        res_sort = self.client.get(reverse('home'), {'urut': 'harga_asc'})
        self.assertEqual(list(res_sort.context['products'])[0], self.p2)

        res_detail = self.client.get(reverse('product_detail', args=[self.p1.id]))
        self.assertEqual(res_detail.status_code, 200)

    def test_blog_and_about_views(self):
        res_blog = self.client.get(reverse('post_list'))
        self.assertEqual(res_blog.status_code, 200)
        self.assertContains(res_blog, 'Info Praktikum P10')

        res_post = self.client.get(reverse('post_detail', args=[self.post.id]))
        self.assertEqual(res_post.status_code, 200)

        res_about = self.client.get(reverse('about'))
        self.assertEqual(res_about.status_code, 200)
