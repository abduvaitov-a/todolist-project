from django.conf import settings
from django.db import models
from django.utils import timezone


class Task(models.Model):
    """Задача, принадлежащая одному пользователю."""

    class Priority(models.IntegerChoices):
        # Число хранится в БД, текст показывается пользователю.
        # Числа нужны, чтобы сортировать по важности: HIGH > MEDIUM > LOW.
        LOW = 1, 'Низкий'
        MEDIUM = 2, 'Средний'
        HIGH = 3, 'Высокий'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,  # удалили пользователя — удалились и его задачи
        related_name='tasks',      # позволяет писать user.tasks.all()
        verbose_name='Пользователь',
    )
    title = models.CharField('Заголовок', max_length=200)
    description = models.TextField('Описание', blank=True)
    priority = models.PositiveSmallIntegerField(
        'Приоритет', choices=Priority.choices, default=Priority.MEDIUM,
    )
    due_date = models.DateField('Срок', null=True, blank=True)
    is_completed = models.BooleanField('Выполнено', default=False)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Изменено', auto_now=True)

    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        # Сначала невыполненные, внутри — самые важные, затем самые новые.
        ordering = ['is_completed', '-priority', '-created_at']
        indexes = [models.Index(fields=['user', 'is_completed'])]

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        """Срок прошёл, а задача ещё не выполнена."""
        return (
            not self.is_completed
            and self.due_date is not None
            and self.due_date < timezone.localdate()
        )
