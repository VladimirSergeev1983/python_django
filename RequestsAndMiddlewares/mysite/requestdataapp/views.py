import os
from django.core.exceptions import ValidationError
from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.conf import settings
from django.contrib import messages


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
    return render(request, "requestdataapp/user-bio-form.html")


def handle_file_upload(request: HttpRequest) -> HttpResponse:
    if request.method == "POST" and request.FILES.get("myfile"):
        myfile = request.FILES["myfile"]

        if not myfile:
            return HttpResponseBadRequest("Файл не выбран.")

        if myfile.content_type not in settings.ALLOWED_MIME_TYPES:
            HttpResponseBadRequest.status_code = 403
            HttpResponseBadRequest.reason_phrase = "Forbidden file type."
            return HttpResponseBadRequest("Недопустимый тип файла.")

        max_size_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024

        if myfile.size > max_size_bytes:
            messages.error(request, "File too large.")
            # raise ValidationError(f"The file exceed the maximum size of "
            #                       f"{settings.MAX_UPLOAD_SIZE / 1024 / 1024} MB.")
            # HttpResponse.status_code = 413
            # HttpResponse.reason_phrase = "File too large."
            # return HttpResponse(f"<h2>Error: {HttpResponse.status_code} {HttpResponse.reason_phrase}</h2>"
            #                     f"<h1>The file exceed the maximum size of "
            #                     f"{settings.MAX_UPLOAD_SIZE / 1024 / 1024} MB.</h1>")
            HttpResponseBadRequest.status_code = 413
            HttpResponseBadRequest.reason_phrase = "File too large."
            return HttpResponseBadRequest("<h1>Превышен допустимый размер файла (1 МБ).</h1>")

        fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, 'requestdataapp/files'))
        filename = fs.save(fs.get_valid_name(myfile.name), myfile)
        messages.success(request, f"File {filename} uploaded successfully!")
        print("saved file", filename)
    return render(request, "requestdataapp/file-upload.html")
