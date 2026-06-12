from django.contrib import admin
from django.utils.html import format_html

from .models import (
    SiteSetting, SEO, Profile, HeroKeyword, TypedRole, Statistic, AboutCard,
    SkillCategory, Skill, Experience, ExperienceHighlight, Project,
    ProjectFeature, Achievement, Certification, Education, Testimonial,
    ContactMessage,
)


class SingletonAdmin(admin.ModelAdmin):
    """Hide 'add' once a row exists and skip the changelist for singletons."""
    def has_add_permission(self, request):
        return not self.model.all_objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SiteSetting)
class SiteSettingAdmin(SingletonAdmin):
    fieldsets = (
        ("Branding", {"fields": ("brand_name", "brand_initials", "logo", "favicon")}),
        ("Theme", {"fields": ("primary_color", "accent_color")}),
        ("Footer", {"fields": ("footer_text",)}),
    )


@admin.register(SEO)
class SEOAdmin(SingletonAdmin):
    fields = ("meta_title", "meta_description", "keywords", "og_image")


@admin.register(Profile)
class ProfileAdmin(SingletonAdmin):
    fieldsets = (
        ("Hero", {"fields": ("greeting", "name", "designation", "tagline",
                             "profile_image", "resume")}),
        ("Availability", {"fields": ("is_available", "available_text",
                                     "location", "work_status")}),
        ("About", {"fields": ("bio", "bio_secondary")}),
        ("Contact & Socials", {"fields": ("email", "phone", "github_url",
                                          "linkedin_url", "leetcode_url", "twitter_url")}),
    )


@admin.register(HeroKeyword)
class HeroKeywordAdmin(admin.ModelAdmin):
    list_display = ("text", "icon", "order")
    list_editable = ("order",)


@admin.register(TypedRole)
class TypedRoleAdmin(admin.ModelAdmin):
    list_display = ("text", "order")
    list_editable = ("order",)


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ("label", "value", "suffix", "order")
    list_editable = ("order",)


@admin.register(AboutCard)
class AboutCardAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order")
    list_editable = ("order",)


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ("name", "percentage", "order")


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "icon", "order")
    list_editable = ("order",)
    inlines = [SkillInline]


class ExperienceHighlightInline(admin.TabularInline):
    model = ExperienceHighlight
    extra = 1
    fields = ("text", "order")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "duration", "is_current", "order")
    list_editable = ("order",)
    inlines = [ExperienceHighlightInline]


class ProjectFeatureInline(admin.TabularInline):
    model = ProjectFeature
    extra = 1
    fields = ("text", "order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category_label", "is_featured", "order", "thumb")
    list_editable = ("order", "is_featured")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProjectFeatureInline]
    readonly_fields = ("thumb",)

    @admin.display(description="Preview")
    def thumb(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:42px;border-radius:6px">', obj.image.url)
        return "—"


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ("title", "date_label", "order")
    list_editable = ("order",)


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "date", "order")
    list_editable = ("order",)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("institution", "degree", "year", "order")
    list_editable = ("order",)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "rating", "order")
    list_editable = ("order",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    actions = ["mark_read"]

    @admin.action(description="Mark selected as read")
    def mark_read(self, request, queryset):
        queryset.update(is_read=True)

    def has_add_permission(self, request):
        return False
