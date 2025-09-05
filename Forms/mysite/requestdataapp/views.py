import os
from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.conf import settings

from .forms import UserBioForm, UploadFileForm


def process_get_view(request: HttpRequest) -> HttpResponse:
    a = request.GET.get("a", "")
    b = request.GET.get("b", "")
    result = a + b
    context = {
        "a": a,
        "b": b,
        "result": result,
    }
    return render(request, "requestdataapp/request-query-params.html", context=context)


def user_form(request: HttpRequest) -> HttpResponse:
    context = {
        "form": UserBioForm(),
    }
    return render(request, "requestdataapp/user-bio-form.html", context=context)


def handle_file_upload(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            myfile = form.cleaned_data["file"]

            if myfile.content_type not in settings.ALLOWED_MIME_TYPES:
                HttpResponseBadRequest.status_code = 403
                HttpResponseBadRequest.reason_phrase = "Forbidden file type."
                return HttpResponseBadRequest("Недопустимый тип файла.")

            max_size_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024

            if myfile.size > max_size_bytes:
                HttpResponseBadRequest.status_code = 413
                HttpResponseBadRequest.reason_phrase = "File too large."
                return HttpResponseBadRequest("<h1>Превышен допустимый размер файла (1 МБ).</h1>")

            fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, 'requestdataapp/files'))
            filename = fs.save(fs.get_valid_name(myfile.name), myfile)
            print("saved file", filename)
    else:
        form = UploadFileForm()

    context = {
        "form": form,
    }

    return render(request, "requestdataapp/file-upload.html", context=context)
