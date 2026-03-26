from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
def test(request):
    print("custom is done")
    return HttpResponse("hello world(test custom)")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test/',test)
]
