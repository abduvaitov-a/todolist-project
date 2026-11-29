from django.conf import settings
from django.db import migrations, models
from django.utils import timezone


def fill_empty_descriptions(apps, schema_editor):
    """Перед тем как запретить NULL в description, заменяем NULL на пустую строку."""
    Task = apps.get_model('task', 'Task')
    Task.objects.filter(description__isnull=True).update(description='')


class Migration(migrations.Migration):

    dependencies = [
        ('task', '0002_alter_task_options_and_more'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(fill_empty_descriptions, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='task',
            name='description',
            field=models.TextField(blank=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='task',
            name='priority',
            field=models.PositiveSmallIntegerField(
                choices=[(1, 'Низкий'), (2, 'Средний'), (3, 'Высокий')],
                default=2,
                verbose_name='Приоритет',
            ),
        ),
        migrations.AddField(
            model_name='task',
            name='due_date',
            field=models.DateField(blank=True, null=True, verbose_name='Срок'),
        ),
        migrations.AddField(
            model_name='task',
            name='updated_at',
            # Существующим задачам один раз проставляем текущее время.
            field=models.DateTimeField(auto_now=True, default=timezone.now, verbose_name='Изменено'),
            preserve_default=False,
        ),
        migrations.AlterField(
            model_name='task',
            name='user',
            field=models.ForeignKey(
                on_delete=models.deletion.CASCADE,
                related_name='tasks',
                to=settings.AUTH_USER_MODEL,
                verbose_name='Пользователь',
            ),
        ),
        migrations.AlterField(
            model_name='task',
            name='title',
            field=models.CharField(max_length=200, verbose_name='Заголовок'),
        ),
        migrations.AlterField(
            model_name='task',
            name='is_completed',
            field=models.BooleanField(default=False, verbose_name='Выполнено'),
        ),
        migrations.AlterField(
            model_name='task',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, verbose_name='Создано'),
        ),
        migrations.AlterModelOptions(
            name='task',
            options={
                'ordering': ['is_completed', '-priority', '-created_at'],
                'verbose_name': 'Задача',
                'verbose_name_plural': 'Задачи',
            },
        ),
        migrations.AddIndex(
            model_name='task',
            index=models.Index(fields=['user', 'is_completed'], name='task_task_user_id_9c3eb2_idx'),
        ),
    ]
