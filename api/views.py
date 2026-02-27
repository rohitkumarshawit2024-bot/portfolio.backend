import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Project, ContactMessage

class ProjectListView(View):
    def get(self, request):
        projects = Project.objects.all().order_by('-id')
        data = [{
            'id': p.id,
            'title': p.title,
            'description': p.description,
            'image_url': p.image_url,
            'live_demo_url': p.live_demo_url,
            'github_url': p.github_url,
            'tech_stack': p.tech_stack.split(',') if p.tech_stack else []
        } for p in projects]
        return JsonResponse({'projects': data})

@method_decorator(csrf_exempt, name='dispatch')
class ContactCreateView(View):
    def post(self, request):
        try:
            data = json.loads(request.body)
            message = ContactMessage.objects.create(
                name=data.get('name', ''),
                email=data.get('email', ''),
                message=data.get('message', '')
            )
            return JsonResponse({'status': 'success', 'id': message.id}, status=201)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
