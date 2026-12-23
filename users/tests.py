from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_register_creates_user_and_profile(self):
        self.assertEqual(self.client.get(reverse('register')).status_code, 200)
        response = self.client.post(reverse('register'), {
            'username': 'demo',
            'email': 'demo@example.com',
            'password1': 'long-test-pass-123',
            'password2': 'long-test-pass-123',
        })
        self.assertRedirects(response, reverse('login'))
        self.assertEqual(str(User.objects.get(username='demo').profile), 'demo Profile')

    def test_profile_page_updates_the_user(self):
        user = User.objects.create_user('demo', password='test-pass-123')
        self.client.force_login(user)
        self.client.post(reverse('profile'), {'username': 'renamed', 'email': 'new@example.com'})
        user.refresh_from_db()
        self.assertEqual((user.username, user.email), ('renamed', 'new@example.com'))

    def test_rejected_username_is_not_shown_as_the_current_one(self):
        User.objects.create_user('taken', password='test-pass-123')
        self.client.force_login(User.objects.create_user('demo', 'demo@example.com', 'test-pass-123'))
        response = self.client.post(reverse('profile'), {'username': 'taken', 'email': 'new@example.com'})
        self.assertContains(response, 'A user with that username already exists.')
        self.assertEqual(response.context['user'].username, 'demo')
        self.assertEqual(response.context['u_form']['username'].value(), 'taken')

    def test_logout_button_posts_and_logs_out(self):
        self.client.force_login(User.objects.create_user('demo', password='test-pass-123'))
        logout_url = reverse('logout')
        self.assertContains(self.client.get(reverse('blog-home')), f'method="post" action="{logout_url}"')
        self.assertContains(self.client.post(logout_url), 'You have been logged out')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_profile_save_keeps_its_arguments(self):
        profile = User.objects.create_user('demo', password='test-pass-123').profile
        # An empty update_fields means "nothing to save", so no query should run.
        with self.assertNumQueries(0):
            profile.save(update_fields=[])
