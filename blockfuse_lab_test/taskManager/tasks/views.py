from django.http import JsonResponse
from .models import task  

# return json response with all tasks
def task_list(request):
    if request.method != 'GET':
        return JsonResponse({"error": "Invalid HTTP method"}, status=400)

    tasks = task.objects.all().values()
    return JsonResponse(list(tasks), safe=False)


# return json response with a single task by id
def task_detail(request, task_id):
    if request.method != 'GET':
        return JsonResponse({"error": "Invalid HTTP method"}, status=400)

    try:
        task_obj = task.objects.get(id=task_id)
        task_data = {
            'id': task_obj.id,
            'title': task_obj.title,
            'due_date': task_obj.due_date,
            'description': task_obj.description,
            'completed': task_obj.completed,
        }
        return JsonResponse(task_data)
    except task.DoesNotExist:
        return JsonResponse({'error': 'Task not found'}, status=404)


# create a new task
def task_create(request):
    if request.method != 'POST':
        return JsonResponse({"error": "Invalid HTTP method"}, status=400)

    title = request.POST.get('title')
    due_date = request.POST.get('due_date')
    description = request.POST.get('description')
    completed = request.POST.get('completed', 'false').lower() == 'true'

    new_task = task.objects.create(
        title=title,
        due_date=due_date,
        description=description,
        completed=completed
    )

    return JsonResponse({"id": new_task.id, "message": "Task created successfully"})


# update an existing task
def task_update(request, task_id):
    if request.method != 'POST':
        return JsonResponse({"error": "Invalid HTTP method"}, status=400)

    try:
        task_obj = task.objects.get(id=task_id)
        task_obj.title = request.POST.get('title', task_obj.title)
        task_obj.due_date = request.POST.get('due_date', task_obj.due_date)
        task_obj.description = request.POST.get('description', task_obj.description)

        completed = request.POST.get('completed')
        if completed is not None:
            task_obj.completed = completed.lower() == 'true'

        task_obj.save()
        return JsonResponse({"message": "Task updated successfully"})

    except task.DoesNotExist:
        return JsonResponse({"error": "Task not found"}, status=404)
