"""
Представления (views) приложения.

Все действия с задачами доступны только вошедшему пользователю (@login_required),
и каждая задача ищется с условием user=request.user — так чужую задачу
нельзя ни увидеть, ни изменить, даже подставив её id в адрес (будет 404).

Всё, что меняет данные (переключение статуса, удаление), принимает только POST:
GET-запросы должны быть безопасными, а POST защищён CSRF-токеном.
"""

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import RegisterForm, TaskForm
from .models import Task

# Вкладки-фильтры на главной: ключ из ?status=... -> условие для queryset
STATUS_FILTERS = {
    'all': Q(),
    'active': Q(is_completed=False),
    'done': Q(is_completed=True),
}


def _redirect_back(request):
    """
    Возвращает пользователя туда, откуда пришёл запрос (с сохранением фильтров).
    Адрес берётся из скрытого поля "next" и проверяется, чтобы нельзя было
    увести пользователя на чужой сайт (open redirect).
    """
    next_url = request.POST.get('next')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('task_list')


def _get_stats(user):
    """Счётчики для карточек статистики — одним SQL-запросом."""
    stats = Task.objects.filter(user=user).aggregate(
        total=Count('id'),
        done=Count('id', filter=Q(is_completed=True)),
        overdue=Count('id', filter=Q(is_completed=False, due_date__lt=timezone.localdate())),
    )
    stats['active'] = stats['total'] - stats['done']
    stats['percent'] = round(stats['done'] * 100 / stats['total']) if stats['total'] else 0
    return stats


@login_required
def task_list(request):
    """Главная страница: статистика, форма добавления, поиск, фильтр и список задач."""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user  # владельца берём из сессии, а не из формы
            task.save()
            messages.success(request, f'Задача «{task.title}» добавлена.')
            return redirect('task_list')
    else:
        form = TaskForm()

    status = request.GET.get('status', 'all')
    if status not in STATUS_FILTERS:
        status = 'all'
    query = request.GET.get('q', '').strip()

    tasks = Task.objects.filter(user=request.user).filter(STATUS_FILTERS[status])
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query))

    context = {
        'form': form,
        'tasks': tasks,
        'stats': _get_stats(request.user),
        'status': status,
        'query': query,
    }
    return render(request, 'task/task_list.html', context)


@login_required
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Изменения сохранены.')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'task/task_form.html', {'form': form, 'task': task})


@login_required
@require_POST
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.is_completed = not task.is_completed
    task.save(update_fields=['is_completed', 'updated_at'])
    return _redirect_back(request)


@login_required
def delete_task(request, pk):
    """GET — страница подтверждения, POST — само удаление."""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.info(request, f'Задача «{task.title}» удалена.')
        return redirect('task_list')
    return render(request, 'task/task_confirm_delete.html', {'task': task})


@login_required
@require_POST
def clear_completed(request):
    """Удаляет все выполненные задачи пользователя."""
    deleted, _ = Task.objects.filter(user=request.user, is_completed=True).delete()
    if deleted:
        messages.info(request, f'Удалено выполненных задач: {deleted}.')
    return _redirect_back(request)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('task_list')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # сразу входим, чтобы не заставлять логиниться повторно
            messages.success(request, f'Добро пожаловать, {user.username}!')
            return redirect('task_list')
    else:
        form = RegisterForm()
    return render(request, 'task/register.html', {'form': form})
