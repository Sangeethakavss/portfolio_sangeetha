"""
All CMS-managed content for the portfolio lives here.

Design notes
------------
* BaseModel  -> UUID primary key + created/updated timestamps + soft delete.
* SingletonModel -> for one-of-a-kind records (Profile, SEO, SiteSetting).
* Everything a visitor sees is editable from the Django admin without code.
"""
import uuid
from django.db import models
from django.utils.text import slugify


# --------------------------------------------------------------------------- #
#  Abstract base models
# --------------------------------------------------------------------------- #
class SoftDeleteQuerySet(models.QuerySet):
    def delete(self):
        return super().update(is_deleted=True)

    def hard_delete(self):
        return super().delete()

    def alive(self):
        return self.filter(is_deleted=False)


class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db).filter(is_deleted=False)

    def all_with_deleted(self):
        return SoftDeleteQuerySet(self.model, using=self._db)


class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)

    objects = SoftDeleteManager()
    all_objects = models.Manager()

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        self.is_deleted = True
        self.save(update_fields=["is_deleted", "updated_at"])

    def hard_delete(self):
        super().delete()


class SingletonModel(BaseModel):
    """Only ever one row; always loaded via .load()."""
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        # Reuse the existing row's pk if present so we never create a second.
        existing = type(self).all_objects.first()
        if existing and existing.pk != self.pk:
            self.pk = existing.pk
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create()
        return obj


# --------------------------------------------------------------------------- #
#  Site-wide settings / SEO / Profile  (singletons)
# --------------------------------------------------------------------------- #
class SiteSetting(SingletonModel):
    brand_name = models.CharField(max_length=120, default="Sangeetha swaminathan")
    brand_initials = models.CharField(max_length=4, default="GS")
    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    favicon = models.ImageField(upload_to="site/", blank=True, null=True)
    primary_color = models.CharField(max_length=9, default="#38bdf8")
    accent_color = models.CharField(max_length=9, default="#2dd4bf")
    footer_text = models.CharField(max_length=255, default="All Rights Reserved.")

    class Meta:
        verbose_name = "Site Setting"

    def __str__(self):
        return "Site Settings"


class SEO(SingletonModel):
    meta_title = models.CharField(max_length=70, default="Sangeetha swaminathan — Python Backend Developer")
    meta_description = models.CharField(max_length=170, blank=True)
    keywords = models.CharField(max_length=255, blank=True, help_text="Comma separated")
    og_image = models.ImageField(upload_to="seo/", blank=True, null=True)

    class Meta:
        verbose_name = "SEO Setting"

    def __str__(self):
        return "SEO Settings"


class Profile(SingletonModel):
    greeting = models.CharField(max_length=60, default="Hello, I'm")
    name = models.CharField(max_length=120, default="Sangeetha swaminathan")
    designation = models.CharField(max_length=120, default="Python Backend Developer")
    tagline = models.TextField(default="Building scalable enterprise applications, secure APIs, and high-performance backend systems.")
    bio = models.TextField(blank=True)
    bio_secondary = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    is_available = models.BooleanField(default=True)
    available_text = models.CharField(max_length=80, default="Available for opportunities")
    location = models.CharField(max_length=120, default="Chennai, India")
    work_status = models.CharField(max_length=80, default="Open to Work")
    # contact / socials
    email = models.EmailField(default="sangeethaswaminathan0230@gmail.com")
    phone = models.CharField(max_length=40, blank=True, default="+91 98765 43210")
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    leetcode_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)

    class Meta:
        verbose_name = "Profile"

    def __str__(self):
        return self.name


# --------------------------------------------------------------------------- #
#  Ordered content collections
# --------------------------------------------------------------------------- #
class OrderedModel(BaseModel):
    order = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True
        ordering = ["order"]


class HeroKeyword(OrderedModel):
    """Floating tech tags around the hero image."""
    text = models.CharField(max_length=40)
    icon = models.CharField(max_length=60, default="fa-solid fa-code",
                            help_text="Font Awesome class, e.g. 'fa-brands fa-python'")

    def __str__(self):
        return self.text


class TypedRole(OrderedModel):
    """Rotating roles in the hero typed.js animation."""
    text = models.CharField(max_length=60)

    def __str__(self):
        return self.text


class Statistic(OrderedModel):
    value = models.CharField(max_length=10, help_text="e.g. 1.5, 10")
    suffix = models.CharField(max_length=5, default="+")
    label = models.CharField(max_length=60)

    def __str__(self):
        return f"{self.value}{self.suffix} {self.label}"


class AboutCard(OrderedModel):
    title = models.CharField(max_length=80)
    description = models.CharField(max_length=160)
    icon = models.CharField(max_length=60, default="fa-solid fa-sitemap")

    def __str__(self):
        return self.title


class SkillCategory(OrderedModel):
    name = models.CharField(max_length=60)
    icon = models.CharField(max_length=60, default="fa-solid fa-layer-group")

    class Meta(OrderedModel.Meta):
        verbose_name_plural = "Skill categories"

    def __str__(self):
        return self.name


class Skill(OrderedModel):
    category = models.ForeignKey(SkillCategory, related_name="skills", on_delete=models.CASCADE)
    name = models.CharField(max_length=60)
    percentage = models.PositiveIntegerField(default=85, help_text="0-100 for progress bars")

    def __str__(self):
        return self.name


class Experience(OrderedModel):
    company = models.CharField(max_length=120)
    company_initials = models.CharField(max_length=4, default="ET")
    role = models.CharField(max_length=120)
    duration = models.CharField(max_length=60, default="Nov 2024 – Present")
    is_current = models.BooleanField(default=True)
    technologies = models.CharField(max_length=255, blank=True, help_text="Comma separated")

    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]

    def __str__(self):
        return f"{self.role} @ {self.company}"


class ExperienceHighlight(OrderedModel):
    experience = models.ForeignKey(Experience, related_name="highlights", on_delete=models.CASCADE)
    text = models.CharField(max_length=200)

    def __str__(self):
        return self.text


class Project(OrderedModel):
    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    category_label = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    technologies = models.CharField(max_length=255, blank=True, help_text="Comma separated")
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    case_study_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=True)

    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or "project"
            slug, n = base, 1
            while Project.all_objects.filter(slug=slug).exclude(pk=self.pk).exists():
                n += 1
                slug = f"{base}-{n}"
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProjectFeature(OrderedModel):
    project = models.ForeignKey(Project, related_name="features", on_delete=models.CASCADE)
    text = models.CharField(max_length=120)

    def __str__(self):
        return self.text


class Achievement(OrderedModel):
    title = models.CharField(max_length=120)
    date_label = models.CharField(max_length=40, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=60, default="fa-solid fa-trophy")
    color = models.CharField(max_length=9, default="#fcd34d")

    def __str__(self):
        return self.title


class Certification(OrderedModel):
    title = models.CharField(max_length=120)
    organization = models.CharField(max_length=120, blank=True)
    date = models.CharField(max_length=40, blank=True)
    credential_url = models.URLField(blank=True)
    icon = models.CharField(max_length=60, default="fa-solid fa-certificate")

    def __str__(self):
        return self.title


class Education(OrderedModel):
    institution = models.CharField(max_length=120)
    institution_initials = models.CharField(max_length=4, default="KE")
    degree = models.CharField(max_length=120)
    cgpa = models.CharField(max_length=20, blank=True)
    year = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.institution


class Testimonial(OrderedModel):
    name = models.CharField(max_length=120)
    company = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    feedback = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)

    def stars(self):
        return range(self.rating)

    def __str__(self):
        return self.name


class ContactMessage(BaseModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}>"
