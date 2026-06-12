from .models import SiteSetting, SEO, Profile


def site_globals(request):
    """Make branding, SEO and profile available to every template."""
    return {
        "site": SiteSetting.load(),
        "seo": SEO.load(),
        "profile": Profile.load(),
    }
