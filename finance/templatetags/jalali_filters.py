# finance/templatetags/jalali_filters.py
from django import template
from django.utils import timezone
import jdatetime

register = template.Library()

@register.filter
def jdate(value):
    """
    تبدیل تاریخ میلادی به شمسی با فرمت YYYY/MM/DD
    اگر مقدار None یا خالی باشد، رشته خالی برمی‌گرداند.
    """
    if not value:
        return ''
    
    try:
        jalali_date = jdatetime.date.fromgregorian(date=value)
        return jalali_date.strftime('%Y/%m/%d')
    except (ValueError, TypeError, AttributeError):
        return str(value)