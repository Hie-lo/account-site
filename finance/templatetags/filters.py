from django import template

register = template.Library()

@register.filter
def intcomma(value):
    try:
        value = int(value)
        return f"{value:,}"
    except (ValueError, TypeError):
        return value