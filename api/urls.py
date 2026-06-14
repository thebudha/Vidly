from django.urls import include, path

from .models import MovieResource

movie_resource = MovieResource()

urlpatterns = [
    path('', include(movie_resource.urls)),
]