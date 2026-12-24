from django.contrib.auth import get_user_model
from django.contrib.admin.sites import site as admin_site
from django.core.exceptions import ValidationError
from django.test import Client, TestCase
from django.urls import reverse

from .models import (
    BlogPost,
    Certificate,
    ContactMessage,
    Profile,
    Project,
    Resume,
    Section,
    SiteSettings,
    SkillGroup,
    SocialLink,
    validate_accent,
)


class PortfolioViewTests(TestCase):
    def test_homepage_hides_sections_without_content(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        for key in ("certificates", "resume", "blog"):
            self.assertNotContains(response, f'id="{key}"')
            self.assertNotContains(response, f'href="#{key}"')
        self.assertContains(response, "Cats vs Dogs Image Classification using CNN")

    def test_changing_subjects_come_from_the_profile(self):
        Profile.objects.update(interests_intro="Reading", interests="One\n\nTwo\nThree\n")
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Reading One, Two and Three.")
        self.assertContains(response, '<span class="shown">One.</span><span>Two.</span>')

        Profile.objects.update(interests="")
        self.assertNotContains(self.client.get(reverse("home")), "interests")

    def test_valid_contact_submission_is_saved(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "Alex Example",
                "email": "alex@example.com",
                "subject": "Hello",
                "message": "I would like to connect.",
            },
        )

        self.assertRedirects(response, f"{reverse('home')}#contact")
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, "alex@example.com")

    def test_contact_form_rejects_invalid_email(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "Alex Example",
                "email": "not-an-email",
                "subject": "Hello",
                "message": "A message",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, "Enter a valid email address.")

    def test_contact_form_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(
            reverse("home"),
            {
                "name": "Alex Example",
                "email": "alex@example.com",
                "subject": "Hello",
                "message": "A message",
            },
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_only_published_posts_are_listed(self):
        BlogPost.objects.create(title="Draft", slug="draft", content="Not public")
        BlogPost.objects.create(
            title="Published", slug="published", content="Public", is_published=True
        )

        response = self.client.get(reverse("blog"))

        self.assertContains(response, "Published")
        self.assertNotContains(response, "Draft")
        self.assertEqual(self.client.get(reverse("blog_detail", args=["draft"])).status_code, 404)

    def test_resume_route_is_not_advertised_without_a_pdf(self):
        response = self.client.get(reverse("home"))

        self.assertNotContains(response, reverse("resume_download"))
        self.assertEqual(self.client.get(reverse("resume_download")).status_code, 404)

    def test_sections_appear_once_they_have_content(self):
        Certificate.objects.create(title="Sample certificate")
        Resume.objects.create(pdf="documents/sample.pdf")
        BlogPost.objects.create(title="Sample post", content="Text", is_published=True)

        response = self.client.get(reverse("home"))

        for key in ("certificates", "resume", "blog"):
            self.assertContains(response, f'id="{key}"')
            self.assertContains(response, f'href="#{key}"')

    def test_page_text_comes_from_the_database(self):
        Profile.objects.update(full_name="Edited Name", title="Edited title", tagline="Edited line")
        SiteSettings.objects.update(accent_color="#123456", form_button="Edited button")
        Section.objects.filter(key="skills").update(heading="Edited heading", menu_label="Edited menu")
        SkillGroup.objects.update(skills="Edited skill")
        SocialLink.objects.update(label="Edited link")
        Project.objects.update(details="Edited label: edited: value")

        response = self.client.get(reverse("home"))

        for text in (
            "Edited Name", "Edited title", "Edited line", "#123456", "Edited button",
            "Edited heading", "Edited menu", "Edited skill", "Edited link",
            "<dt>Edited label</dt><dd>edited: value</dd>",
        ):
            self.assertContains(response, text)

    def test_sections_can_be_hidden_and_reordered(self):
        Section.objects.filter(key="skills").update(is_visible=False)
        Section.objects.filter(key="contact").update(sort_order=1)

        html = self.client.get(reverse("home")).content.decode()

        self.assertNotIn('id="skills"', html)
        self.assertLess(html.index('id="contact"'), html.index('id="about"'))

    def test_accent_must_be_a_readable_colour(self):
        validate_accent("#003893")
        for value in ("blue", "#fff", "#ffff00", "#003893;color:red"):
            with self.assertRaises(ValidationError):
                validate_accent(value)

    def test_every_admin_page_opens(self):
        self.client.force_login(get_user_model().objects.create_superuser("owner", password=None))
        for model in admin_site._registry:
            if model._meta.app_label != "portfolio":
                continue
            base = f"admin:portfolio_{model._meta.model_name}"
            response = self.client.get(reverse(f"{base}_changelist"), follow=True)
            self.assertEqual(response.status_code, 200, model)
            record = model.objects.first()
            if record:
                url = reverse(f"{base}_change", args=[record.pk])
                self.assertEqual(self.client.get(url).status_code, 200, model)
