from django.http import JsonResponse # type: ignore

def hello_world(request):
    return JsonResponse({"Message": "Hello World!"})

