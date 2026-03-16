from django import template
register = template.Library()

@register.filter
def get_item(dictionary, key):
    if isinstance(dictionary, dict):
        return dictionary.get(key, '')
    return ''

@register.filter
def get_centre_total(solution, centre):
    total = 0
    for region in solution:
        total += solution[region].get(centre, 0)
    return total

@register.filter
def mul(value, arg):
    try:
        return float(value) * float(arg)
    except:
        return ''
