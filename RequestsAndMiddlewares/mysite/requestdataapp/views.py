from django.core.exceptions import ValidationError
from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse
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

        if myfile.size > settings.MAX_UPLOAD_SIZE:
            messages.error(request, "File too large.")
            # raise ValidationError(f"The file exceed the maximum size of "
            #                       f"{settings.MAX_UPLOAD_SIZE / 1024 / 1024} MB.")
            HttpResponse.status_code = 413
            HttpResponse.reason_phrase = "File too large."
            return HttpResponse(f"<h2>Error: {HttpResponse.status_code} {HttpResponse.reason_phrase}</h2>"
                                f"<h1>The file exceed the maximum size of "
                                f"{settings.MAX_UPLOAD_SIZE / 1024 / 1024} MB.</h1>")

        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        messages.success(request, f"File {filename} uploaded successfully!")
        print("saved file", filename)
    return render(request, "requestdataapp/file-upload.html")
