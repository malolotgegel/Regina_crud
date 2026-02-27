import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message


@csrf_exempt
def create_message(request, message_id=None):


    if request.method == "POST":
        data = json.loads(request.body)


        message = Message.objects.create(
            name=data.get("name"),
            department=data.get("department"),
            projects=data.get("projects")
        )


        return JsonResponse({
            "status": "success",
            "id": message.id,
            "message": "Saved successfully"
        })




    if request.method == "GET":



        if message_id:
            try:
                message = Message.objects.get(id=message_id)
                return JsonResponse({
                    "id": message.id,
                    "name": message.name,
                    "department": message.department,
                    "projects": message.projects,
                    "created_at": message.created_at
                })
            except Message.DoesNotExist:
                return JsonResponse({"error": "Message not found"}, status=404)



        messages = list(Message.objects.values())
        return JsonResponse(messages, safe=False)





    if request.method == "PUT":
        if not message_id:
            return JsonResponse({"error": "Message ID required"}, status=400)


        try:
            message = Message.objects.get(id=message_id)
            data = json.loads(request.body)


            message.name = data.get("name", message.name)
            message.email = data.get("department", message.department)
            message.content = data.get("projects", message.projects)
            message.save()


            return JsonResponse({"status": "Updated successfully"})
        except Message.DoesNotExist:
            return JsonResponse({"error": "Message not found"}, status=404)


    if request.method == "DELETE":
        if not message_id:
            return JsonResponse({"error": "Message ID required"}, status=400)


        try:
            message = Message.objects.get(id=message_id)
            message.delete()
            return JsonResponse({"status": "Deleted successfully"})
        except Message.DoesNotExist:
            return JsonResponse({"error": "Message not found"}, status=404)


    return JsonResponse({"error": "Invalid request"}, status=400)