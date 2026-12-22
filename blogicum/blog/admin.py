from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.db.models import Count

from .models import Category, Comment, Location, Post

User = get_user_model()


@admin.action(description='Опубликовать выбранные записи')
def make_published(modeladmin, request, queryset):
    queryset.update(is_published=True)


@admin.action(description='Снять с публикации выбранные записи')
def make_unpublished(modeladmin, request, queryset):
    queryset.update(is_published=False)


admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        'id',
        'username',
        'email',
        'first_name',
        'last_name',
        'is_staff',
        'is_active',
        'posts_count',
    )
    list_display_links = ('username', 'id')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_active')

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.annotate(_posts_count=Count('posts'))

    @admin.display(description='Постов у пользователя',
                   ordering='_posts_count')
    def posts_count(self, obj):
        return obj._posts_count


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    actions = (make_published, make_unpublished)
    search_fields = ('title', 'text')
    list_display = (
        'id',
        'title',
        'author',
        'category',
        'location',
        'pub_date',
        'is_published',
        'created_at',
    )
    list_display_links = ('title',)
    list_editable = ('category', 'location', 'is_published')
    list_filter = ('is_published', 'category', 'pub_date', 'created_at')
    list_per_page = 20
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    actions = (make_published, make_unpublished)
    search_fields = ('title', 'slug')
    list_display = (
        'pk',
        'title',
        'slug',
        'is_published',
        'created_at',
    )
    list_editable = ('slug', 'is_published')
    list_filter = ('is_published', 'created_at')
    empty_value_display = '-пусто-'


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    actions = (make_published, make_unpublished)
    search_fields = ('name',)
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('is_published', 'created_at')
    empty_value_display = '-пусто-'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    search_fields = ('text', 'author__username')
    list_display = ('id', 'post', 'author', 'created_at')
    list_filter = ('created_at',)
    empty_value_display = '-пусто-'
