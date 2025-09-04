from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post, Category, Tag

class PostModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpass123',
            role='author'
        )
        self.category = Category.objects.create(name='تست دسته', slug='test-category')
        self.tag = Tag.objects.create(name='تست برچسب', slug='test-tag')
        self.post = Post.objects.create(
            title='پست آزمایشی',
            content='محتوای تست',
            author=self.user,
            status='published'
        )
        self.post.categories.add(self.category)
        self.post.tags.add(self.tag)

    def test_post_creation(self):
        """تست ایجاد پست"""
        self.assertEqual(self.post.title, 'پست آزمایشی')
        self.assertEqual(self.post.slug, 'پست-آزمایشی')
        self.assertEqual(self.post.author.username, 'testuser')
        self.assertEqual(self.post.status, 'published')

    def test_category_and_tag(self):
        """تست ارتباط دسته‌بندی و برچسب با پست"""
        self.assertIn(self.category, self.post.categories.all())
        self.assertIn(self.tag, self.post.tags.all())

class PostViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpass123',
            role='author'
        )
        self.post = Post.objects.create(
            title='پست آزمایشی',
            content='محتوای تست',
            author=self.user,
            status='published'
        )

    def test_home_view(self):
        """تست صفحه اصلی"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'blog/home.html')
        self.assertContains(response, 'پست آزمایشی')

    def test_post_detail_view(self):
        """تست صفحه جزئیات پست"""
        response = self.client.get(reverse('post_detail', args=[self.post.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'blog/post_detail.html')
        self.assertContains(response, 'محتوای تست')

    def test_post_create_view_authenticated(self):
        """تست ایجاد پست توسط کاربر لاگین‌شده"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('post_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'blog/post_form.html')

    def test_post_create_view_unauthenticated(self):
        """تست عدم دسترسی به ایجاد پست برای کاربر لاگین‌نشده"""
        response = self.client.get(reverse('post_create'))
        self.assertEqual(response.status_code, 302)  # ریدایرکت به لاگین