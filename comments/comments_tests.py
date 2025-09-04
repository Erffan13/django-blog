from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from blog.models import Post
from .models import Comment

class CommentModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.post = Post.objects.create(
            title='پست آزمایشی',
            content='محتوای تست',
            author=self.user,
            status='published'
        )
        self.comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            content='نظر آزمایشی',
            approved=True
        )

    def test_comment_creation(self):
        """تست ایجاد نظر"""
        self.assertEqual(self.comment.content, 'نظر آزمایشی')
        self.assertEqual(self.comment.post.title, 'پست آزمایشی')
        self.assertEqual(self.comment.author.username, 'testuser')
        self.assertTrue(self.comment.approved)

    def test_comment_str(self):
        """تست متد __str__ نظر"""
        self.assertEqual(str(self.comment), 'نظر از testuser روی پست آزمایشی')

class CommentViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.post = Post.objects.create(
            title='پست آزمایشی',
            content='محتوای تست',
            author=self.user,
            status='published'
        )

    def test_comment_create_view(self):
        """تست ارسال نظر"""
        response = self.client.post(
            reverse('comment_create', args=[self.post.pk]),
            {'name': 'مهمان', 'email': 'guest@example.com', 'content': 'نظر تستی'}
        )
        self.assertEqual(response.status_code, 302)  # ریدایرکت به جزئیات پست
        self.assertEqual(Comment.objects.count(), 1)
        comment = Comment.objects.first()
        self.assertEqual(comment.content, 'نظر تستی')
        self.assertEqual(comment.name, 'مهمان')