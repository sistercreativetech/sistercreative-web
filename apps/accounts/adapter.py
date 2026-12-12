from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.urls import reverse


class AccountAdapter(DefaultAccountAdapter):
    """Arahkan admin ke dashboard dan member ke area member setelah login/daftar."""

    def get_login_redirect_url(self, request):
        user = request.user
        if user.is_authenticated and user.is_staff:
            return reverse("dashboard:home")
        return reverse("members:home")


class SocialAccountAdapter(DefaultSocialAccountAdapter):
    """Login Google: isi nama lengkap dari profil Google sebagai saran di form daftar."""

    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)
        name = data.get("name") or " ".join(
            part for part in [data.get("first_name"), data.get("last_name")] if part
        )
        user.full_name = " ".join((name or "").split())[:120]
        return user

    def get_signup_form_initial_data(self, sociallogin):
        initial = super().get_signup_form_initial_data(sociallogin)
        initial["full_name"] = sociallogin.user.full_name
        return initial
