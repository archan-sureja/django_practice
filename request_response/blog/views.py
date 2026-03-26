from django.shortcuts import get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest,HttpRequest
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
import json
from .models import BlogPost


@require_http_methods(["POST", "GET"])
@csrf_exempt
def create_or_list_post(request : HttpRequest):
    if request.method == "POST":
        body = json.loads(request.body)
        title = body.get("title", "")
        content = body.get("content", "")
        
        if len(title) > 0 and len(content) >= 10:
            new_blog = BlogPost.objects.create(title=title, content=content)
            return JsonResponse(new_blog.to_dict(), status=201)
        else:
            return HttpResponseBadRequest("Invalid data")

    else:
        posts = BlogPost.objects.all()
        data = [post.to_dict() for post in posts]
        return JsonResponse(data, safe=False)


@require_http_methods(["GET"])
def get_post(request, id):
    post = get_object_or_404(BlogPost, id=id)
    return JsonResponse(post.to_dict())