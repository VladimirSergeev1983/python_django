from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LogoutView
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import reverse, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView, CreateView, UpdateView, ListView, DetailView

from .forms import ProfileForm
from .models import Profile


class AboutMeView(TemplateView):
    template_name = "myauth/about-me.html"


class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = "myauth/register.html"
    success_url = reverse_lazy("myauth:about-me")

    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object)
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password")
        user = authenticate(
            self.request,
            username=username,
            password=password,
        )
        login(request=self.request, user=user)
        return response


class UserProfileUpdateView(UserPassesTestMixin, UpdateView):
    model = Profile
    template_name = "myauth/profile_update_form.html"
    # template_name_suffix = "_update_form"
    form_class = ProfileForm

    def test_func(self):
        self.object = self.get_object()
        if self.request.user == self.object.user \
                or self.request.user.is_superuser \
                or self.request.user.is_staff:
            return True

    def get_success_url(self):
        return reverse(
            "myauth:user_details",
            kwargs={"pk": self.object.user.pk},
        )


class UsersListView(ListView):
    template_name = "myauth/users-list.html"
    model = User
    context_object_name = "users"


class UserDetailsView(DetailView):
    template_name = "myauth/users-details.html"
    model = User
    context_object_name = "user"


class MyLogoutView(LogoutView):
    next_page = reverse_lazy("myauth:login")


def logout_view(request: HttpRequest):
    logout(request)
    return redirect(reverse("myauth:login"))


@user_passes_test(lambda u: u.is_superuser)
def set_cookie_view(request: HttpRequest) -> HttpResponse:
    response = HttpResponse("Cookie set")
    response.set_cookie("fizz", "buzz", max_age=3600)
    return response


def get_cookie_view(request: HttpRequest) -> HttpResponse:
    value = request.COOKIES.get("fizz", "default value")
    return HttpResponse(f"Cookie value: {value!r}")


@permission_required("myauth.view_profile", raise_exception=True)
def set_session_view(request: HttpRequest) -> HttpResponse:
    request.session["foobar"] = "spameggs"
    return HttpResponse("Session set!")


@login_required
def get_session_view(request: HttpRequest) -> HttpResponse:
    value = request.session.get("foobar", "default")
    return HttpResponse(f"Session value: {value!r}")


class FooBarView(View):
    def get(self, request: HttpRequest) -> JsonResponse:
        return JsonResponse({"foo": "bar", "spam": "eggs"})
