from django.views.decorators.csrf import csrf_exempt
from .services.rag_loader import load_and_chunk
from .services.rag_store import store_chunks
from .services.rag_query import answer_query
from django.http import JsonResponse
from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from core import models
import json
import uuid
import os

def index(request):
    return render(request, 'base.html')

def documents(request):
	user_docs = fetch_docs(request.user)
	return render(request, 'partials/documents.html', {"documents": json.dumps(user_docs)})

def chats(request):
    return render(request, 'partials/chats.html')

def notes(request):
    return HttpResponse("<h2>Notes Content Loaded!</h2>")

def chat_window(request):
    return render(request, 'partials/chat_window.html')

@csrf_exempt
def chat_page(request):
	if request.method == "POST":
		message = request.POST.get("message", "")
		pdf_files = request.FILES.getlist("pdfs")

		print("User message:", message)
		print("PDF files:", pdf_files)

		# chunks = load_and_chunk(pdf_files[0])
		# print(chunks,"chunks----")

		return JsonResponse({
			"ai_response": "AI response here"
		})

	return render(request, 'chat.html')

@csrf_exempt
def upload_doc(request):
	if "file" not in request.FILES:
		return JsonResponse({"error": "No file provided"}, status=400)
	
	file = request.FILES["file"]
	user = request.user

	# Save metadata in DB
	doc = models.Document.objects.create(
		user=user,
		original_name=file.name,
	)
	# Create folder: media/docs/<user_id>/
	user_folder = os.path.join(settings.MEDIA_ROOT, f"docs/{user.id}")
	os.makedirs(user_folder, exist_ok=True)

	ext = file.name.split('.')[-1]
	unique_id = uuid.uuid4()
	filename = f"user_{user.id}__doc_{doc.id}__{unique_id}.{ext}"
	final_path = os.path.join(user_folder, filename)

	# Save file manually
	with open(final_path, "wb+") as destination:
		for chunk in file.chunks():
			destination.write(chunk)
	
	doc.file_path = f"docs/{user.id}/{filename}"

	chunks = load_and_chunk(final_path)
	ids = store_chunks(chunks)

	# Save vector IDs in the document record
	doc.vector_id = ",".join(ids)
	doc.save()

	return JsonResponse({
        "message": "File uploaded successfully",
        "id": doc.id,
        "file_name": file.name,
        "file_url": doc.final_path
    })

def fetch_docs(user):
	docs = models.Document.objects.filter(user=user).order_by("-uploaded_at")

	data = [
		{
			"name": d.original_name,
			"url": f"/media/{d.file_path}",
			"uploaded_at": d.uploaded_at.strftime("%Y-%m-%d %H:%M")
		}
		for d in docs
	]

	return data


def ask(request):
	query = request.GET.get("q")
	answer = answer_query(query)
	return JsonResponse({"answer": answer})

