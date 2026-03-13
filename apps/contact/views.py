from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import ContactForm
from .models import ContactMessage


class ContactView(CreateView):
    model = ContactMessage
    form_class = ContactForm
    template_name = "contact/contact.html"
    success_url = reverse_lazy("contact:contact")

    def form_valid(self, form):
        messages.success(
            self.request,
            "Xabaringiz qabul qilindi. Mutaxassislarimiz tez orada siz bilan bog'lanadi.",
        )
        return super().form_valid(form)
