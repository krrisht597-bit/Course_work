from django.contrib import admin
from .models import Order, Product, Movie, Review, Playlist


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'user', 'status', 'ordered_on')
    list_filter = ('status',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'seller', 'created_on')


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    # Django's admin automatically respects the model's add/change/view/delete
    # permissions. MovieCritic gets add+change+view, MovieFan gets view only
    # (assigned in the setup_groups_and_permissions management command), so
    # no custom code is needed here for Task 3 — the built-in permission
    # system already does the job.
    list_display = ('movie', 'reviewer', 'rating')


# ------------------------------------------------------------------
# Task 5: Playlist admin — only users in the 'Admin' group may view or
# edit it. Everyone else (including other staff users) is denied.
# ------------------------------------------------------------------
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'song_count')

    def _user_in_admin_group(self, request):
        return request.user.is_superuser or request.user.groups.filter(name='Admin').exists()

    def has_module_permission(self, request):
        # Controls whether "Playlist" shows up at all on the admin index page
        return self._user_in_admin_group(request)

    def has_view_permission(self, request, obj=None):
        return self._user_in_admin_group(request)

    def has_add_permission(self, request):
        return self._user_in_admin_group(request)

    def has_change_permission(self, request, obj=None):
        return self._user_in_admin_group(request)

    def has_delete_permission(self, request, obj=None):
        return self._user_in_admin_group(request)


admin.site.register(Playlist, PlaylistAdmin)
