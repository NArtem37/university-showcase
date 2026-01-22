from django.db import models

# Create your models here.

from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Project(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="projects")

    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    customer = models.CharField("Заказчик", max_length=200, blank=True)
    authors = models.CharField("Авторы", max_length=200, blank=True)

    year = models.PositiveIntegerField("Год", db_index=True)

    # Свободные теги: храним строкой "tag1, tag2, tag3"
    tags = models.CharField("Теги", max_length=400, blank=True, help_text="Через запятую")

    # Главная обложка
    cover = models.ImageField("Обложка", upload_to="covers/", blank=True, null=True)

    # Файл презентации
    presentation = models.FileField(
        "Презентация (PDF/PPT/PPTX)",
        upload_to="presentations/",
        blank=True,
        null=True,
    )

    # Видео от автора (mp4)
    video = models.FileField("Видео (MP4)", upload_to="videos/", blank=True, null=True)

    views_count = models.PositiveIntegerField("Просмотры", default=0)
    likes_count = models.PositiveIntegerField("Лайки", default=0)

    created_at = models.DateTimeField("Дата загрузки", auto_now_add=True)
    updated_at = models.DateTimeField("Дата изменения", auto_now=True)

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def tags_list(self):
        # нормализация тегов в списке
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField("Фото", upload_to="project_images/")
    caption = models.CharField("Подпись", max_length=200, blank=True)

    class Meta:
        verbose_name = "Фото проекта"
        verbose_name_plural = "Фото проекта"
        ordering = ["id"]

    def __str__(self):
        return f"Фото: {self.project.title}"
