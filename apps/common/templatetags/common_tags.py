from django import template


register = template.Library()


@register.simple_tag
def active_path(request, pattern):
    return "is-active" if request.path.startswith(pattern) else ""
