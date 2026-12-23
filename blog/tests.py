from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user('author', password='test-pass-123')
        cls.other = User.objects.create_user('other', password='test-pass-123')
        cls.post = Post.objects.create(title='First post', content='Hello', author=cls.author)

    def test_public_pages_load(self):
        for url in (
            reverse('blog-home'),
            reverse('blog-about'),
            reverse('post-detail', args=[self.post.pk]),
        ):
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_home_lists_newest_post_first(self):
        Post.objects.create(title='Second post', content='Hi', author=self.author)
        titles = [post.title for post in self.client.get(reverse('blog-home')).context['posts']]
        self.assertEqual(titles, ['Second post', 'First post'])

    def test_create_requires_login(self):
        url = reverse('post-create')
        self.assertRedirects(self.client.get(url), f"{reverse('login')}?next={url}")

    def test_create_sets_author_to_logged_in_user(self):
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse('post-create')).status_code, 200)
        self.client.post(reverse('post-create'), {'title': 'New', 'content': 'Body'})
        self.assertEqual(Post.objects.get(title='New').author, self.other)

    def test_only_the_author_can_update_or_delete(self):
        urls = [reverse(name, args=[self.post.pk]) for name in ('post-update', 'post-delete')]
        self.client.force_login(self.other)
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.post(url).status_code, 403)

        self.client.force_login(self.author)
        self.client.post(urls[0], {'title': 'Edited', 'content': 'Hello'})
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, 'Edited')
        self.client.post(urls[1])
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())
