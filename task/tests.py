"""
Тесты приложения. Запуск: python manage.py test
"""

from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Task

PASSWORD = 'StrongPass-123'


class TaskModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('alice', password=PASSWORD)

    def test_str_returns_title(self):
        task = Task.objects.create(user=self.user, title='Купить молоко')
        self.assertEqual(str(task), 'Купить молоко')

    def test_default_priority_is_medium(self):
        task = Task.objects.create(user=self.user, title='Задача')
        self.assertEqual(task.priority, Task.Priority.MEDIUM)

    def test_is_overdue(self):
        yesterday = timezone.localdate() - timedelta(days=1)
        tomorrow = timezone.localdate() + timedelta(days=1)

        self.assertTrue(Task(user=self.user, title='a', due_date=yesterday).is_overdue)
        self.assertFalse(Task(user=self.user, title='b', due_date=tomorrow).is_overdue)
        self.assertFalse(Task(user=self.user, title='c').is_overdue)
        # выполненная задача не считается просроченной
        self.assertFalse(Task(user=self.user, title='d', due_date=yesterday, is_completed=True).is_overdue)

    def test_ordering_active_first_then_by_priority(self):
        low = Task.objects.create(user=self.user, title='low', priority=Task.Priority.LOW)
        high = Task.objects.create(user=self.user, title='high', priority=Task.Priority.HIGH)
        done = Task.objects.create(user=self.user, title='done', priority=Task.Priority.HIGH, is_completed=True)

        self.assertEqual(list(Task.objects.all()), [high, low, done])


class AuthTests(TestCase):
    def test_task_list_requires_login(self):
        response = self.client.get(reverse('task_list'))
        self.assertRedirects(response, f"{reverse('login')}?next=/")

    def test_register_creates_user_and_logs_in(self):
        response = self.client.post(reverse('register'), {
            'username': 'bob', 'password1': PASSWORD, 'password2': PASSWORD,
        })
        self.assertRedirects(response, reverse('task_list'))
        self.assertTrue(User.objects.filter(username='bob').exists())
        self.assertEqual(int(self.client.session['_auth_user_id']), User.objects.get(username='bob').pk)

    def test_register_rejects_weak_password(self):
        response = self.client.post(reverse('register'), {
            'username': 'bob', 'password1': '123', 'password2': '123',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='bob').exists())

    def test_login_and_logout(self):
        User.objects.create_user('alice', password=PASSWORD)

        response = self.client.post(reverse('login'), {'username': 'alice', 'password': PASSWORD})
        self.assertRedirects(response, reverse('task_list'))

        response = self.client.post(reverse('logout'))
        self.assertRedirects(response, reverse('login'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_login_with_wrong_password_shows_error(self):
        User.objects.create_user('alice', password=PASSWORD)
        response = self.client.post(reverse('login'), {'username': 'alice', 'password': 'wrong'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].non_field_errors())


class TaskViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('alice', password=PASSWORD)
        self.client.force_login(self.user)

    def test_create_task(self):
        response = self.client.post(reverse('task_list'), {
            'title': 'Новая задача', 'description': '', 'priority': Task.Priority.HIGH, 'due_date': '',
        })
        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get()
        self.assertEqual(task.user, self.user)
        self.assertEqual(task.priority, Task.Priority.HIGH)

    def test_create_task_with_blank_title_fails(self):
        response = self.client.post(reverse('task_list'), {'title': '   ', 'priority': Task.Priority.LOW})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Task.objects.exists())

    def test_filter_by_status(self):
        Task.objects.create(user=self.user, title='active')
        Task.objects.create(user=self.user, title='done', is_completed=True)

        active = self.client.get(reverse('task_list'), {'status': 'active'}).context['tasks']
        done = self.client.get(reverse('task_list'), {'status': 'done'}).context['tasks']

        self.assertEqual([t.title for t in active], ['active'])
        self.assertEqual([t.title for t in done], ['done'])

    def test_search(self):
        Task.objects.create(user=self.user, title='Read a book')
        Task.objects.create(user=self.user, title='Go shopping', description='buy a book too')
        Task.objects.create(user=self.user, title='Walk the dog')

        tasks = self.client.get(reverse('task_list'), {'q': 'book'}).context['tasks']
        self.assertEqual(len(tasks), 2)

    def test_stats(self):
        Task.objects.create(user=self.user, title='a')
        Task.objects.create(user=self.user, title='b', is_completed=True)
        Task.objects.create(user=self.user, title='c', due_date=timezone.localdate() - timedelta(days=2))

        stats = self.client.get(reverse('task_list')).context['stats']
        self.assertEqual(stats, {'total': 3, 'done': 1, 'active': 2, 'overdue': 1, 'percent': 33})

    def test_edit_task(self):
        task = Task.objects.create(user=self.user, title='Старое')
        response = self.client.post(reverse('edit_task', args=[task.pk]), {
            'title': 'Новое', 'priority': Task.Priority.LOW,
        })
        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertEqual(task.title, 'Новое')

    def test_toggle_task(self):
        task = Task.objects.create(user=self.user, title='Задача')
        self.client.post(reverse('toggle_task', args=[task.pk]))
        task.refresh_from_db()
        self.assertTrue(task.is_completed)

    def test_toggle_keeps_filter_in_redirect(self):
        task = Task.objects.create(user=self.user, title='Задача')
        response = self.client.post(reverse('toggle_task', args=[task.pk]), {'next': '/?status=active'})
        self.assertRedirects(response, '/?status=active')

    def test_toggle_ignores_external_next_url(self):
        task = Task.objects.create(user=self.user, title='Задача')
        response = self.client.post(reverse('toggle_task', args=[task.pk]), {'next': 'https://evil.com/'})
        self.assertRedirects(response, reverse('task_list'))

    def test_toggle_and_delete_reject_get(self):
        """Изменяющие действия не должны срабатывать по обычной ссылке."""
        task = Task.objects.create(user=self.user, title='Задача')

        self.assertEqual(self.client.get(reverse('toggle_task', args=[task.pk])).status_code, 405)
        self.client.get(reverse('delete_task', args=[task.pk]))  # только страница подтверждения

        task.refresh_from_db()
        self.assertFalse(task.is_completed)

    def test_delete_task(self):
        task = Task.objects.create(user=self.user, title='Задача')
        response = self.client.post(reverse('delete_task', args=[task.pk]))
        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.exists())

    def test_clear_completed(self):
        Task.objects.create(user=self.user, title='active')
        Task.objects.create(user=self.user, title='done', is_completed=True)
        self.client.post(reverse('clear_completed'))
        self.assertEqual([t.title for t in Task.objects.all()], ['active'])


class TaskIsolationTests(TestCase):
    """Пользователь не должен видеть и менять чужие задачи."""

    def setUp(self):
        self.alice = User.objects.create_user('alice', password=PASSWORD)
        self.bob = User.objects.create_user('bob', password=PASSWORD)
        self.bobs_task = Task.objects.create(user=self.bob, title='Задача Боба')
        self.client.force_login(self.alice)

    def test_list_shows_only_own_tasks(self):
        Task.objects.create(user=self.alice, title='Задача Алисы')
        tasks = self.client.get(reverse('task_list')).context['tasks']
        self.assertEqual([t.title for t in tasks], ['Задача Алисы'])

    def test_cannot_touch_foreign_task(self):
        pk = self.bobs_task.pk
        self.assertEqual(self.client.get(reverse('edit_task', args=[pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('toggle_task', args=[pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('delete_task', args=[pk])).status_code, 404)
        self.assertTrue(Task.objects.filter(pk=pk, is_completed=False).exists())

    def test_clear_completed_does_not_touch_foreign_tasks(self):
        self.bobs_task.is_completed = True
        self.bobs_task.save()
        self.client.post(reverse('clear_completed'))
        self.assertTrue(Task.objects.filter(pk=self.bobs_task.pk).exists())
