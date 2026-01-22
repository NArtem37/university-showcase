from django.shortcuts import render

# Create your views here.

from django.db.models import Q, F
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_POST

from .models import Project, Category


SORT_OPTIONS = {
    "new": ("-created_at", "Сначала новые"),
    "old": ("created_at", "Сначала старые"),
    "popular": ("-views_count", "По популярности (просмотры)"),
    "alpha": ("title", "По алфавиту (А-Я)"),
}


def project_list(request):
    qs = Project.objects.select_related("category").prefetch_related("images").all()

    categories = Category.objects.all()

    # параметры фильтрации
    category_slug = request.GET.get("category", "").strip()
    tag = request.GET.get("tag", "").strip()
    customer = request.GET.get("customer", "").strip()
    year = request.GET.get("year", "").strip()
    search = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "new").strip()

    if category_slug:
        qs = qs.filter(category__slug=category_slug)

    if year.isdigit():
        qs = qs.filter(year=int(year))

    if customer:
        qs = qs.filter(customer__icontains=customer)

    # теги: ищем подстроку "tag" внутри строки tags
    if tag:
        qs = qs.filter(tags__icontains=tag)

    # поиск по названию/описанию/тегам/заказчику/авторам
    if search:
        qs = qs.filter(
            Q(title__icontains=search)
            | Q(description__icontains=search)
            | Q(tags__icontains=search)
            | Q(customer__icontains=search)
            | Q(authors__icontains=search)
        )

    order_by = SORT_OPTIONS.get(sort, SORT_OPTIONS["new"])[0]
    qs = qs.order_by(order_by)

    context = {
        "projects": qs,
        "categories": categories,
        "sort_options": SORT_OPTIONS,
        "filters": {
            "category": category_slug,
            "tag": tag,
            "customer": customer,
            "year": year,
            "q": search,
            "sort": sort,
        },
    }
    return render(request, "projects/project_list.html", context)


def project_detail(request, pk):
    project = get_object_or_404(
        Project.objects.select_related("category").prefetch_related("images"),
        pk=pk
    )

    # просмотры: считаем уникально на сессию
    key = f"viewed_project_{project.pk}"
    if not request.session.get(key):
        Project.objects.filter(pk=project.pk).update(views_count=F("views_count") + 1)
        request.session[key] = True
        project.refresh_from_db(fields=["views_count"])

    liked_key = f"liked_project_{project.pk}"
    is_liked = bool(request.session.get(liked_key))

    return render(request, "projects/project_detail.html", {"project": project, "is_liked": is_liked})


@require_POST
def like_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    liked_key = f"liked_project_{project.pk}"

    # лайк 1 раз на сессию (MVP)
    if not request.session.get(liked_key):
        Project.objects.filter(pk=project.pk).update(likes_count=F("likes_count") + 1)
        request.session[liked_key] = True

    return redirect("projects:detail", pk=pk)
