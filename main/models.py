from django.db import models


class Plan(models.Model):
    """A price plan, for example Basic, Pro or Premium."""

    name = models.CharField(max_length=100)
    price = models.CharField(
        max_length=30, help_text="Example: 4,999 (add your currency symbol if you like)"
    )
    old_price = models.CharField(
        max_length=30, blank=True, help_text="Crossed-out price (optional)"
    )
    description = models.CharField(max_length=200, blank=True)
    features = models.TextField(help_text="Write one feature per line")
    is_popular = models.BooleanField(
        default=False, help_text="Shows a 'Most Popular' badge"
    )
    order = models.PositiveIntegerField(default=0, help_text="Smaller number shows first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name

    @property
    def feature_list(self):
        return [line.strip() for line in self.features.splitlines() if line.strip()]


class Module(models.Model):
    """One chapter of the course (curriculum)."""

    title = models.CharField(max_length=150)
    description = models.CharField(max_length=250, blank=True)
    topics = models.TextField(blank=True, help_text="Write one topic per line")
    order = models.PositiveIntegerField(default=0, help_text="Smaller number shows first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title

    @property
    def topic_list(self):
        return [line.strip() for line in self.topics.splitlines() if line.strip()]


class FAQ(models.Model):
    """A question and its answer."""

    question = models.CharField(max_length=250)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0, help_text="Smaller number shows first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question


class Testimonial(models.Model):
    """What a student says about the course."""

    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True, help_text="Example: Freelancer")
    text = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True)
    order = models.PositiveIntegerField(default=0, help_text="Smaller number shows first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


class SampleVideo(models.Model):
    """An AI video shown in the gallery on the home page."""

    title = models.CharField(max_length=150)
    video_url = models.URLField(blank=True, help_text="Paste the YouTube link")
    thumbnail = models.ImageField(upload_to="thumbnails/", blank=True)
    order = models.PositiveIntegerField(default=0, help_text="Smaller number shows first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title