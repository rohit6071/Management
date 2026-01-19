from django.urls import path
from .views import *
# from . import views
urlpatterns = [
    # path('admin/', admin.site.urls),
    path("home/",home),
]
