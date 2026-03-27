import locale
import datetime

# Intentar establecer el idioma en español de Chile (es_CL)
try:
    locale.setlocale(locale.LC_ALL, 'es_CL.UTF-8')
except locale.Error:
    try:
        locale.setlocale(locale.LC_ALL, 'es_CL')
    except locale.Error:
        # Fallback predeterminado
        pass

def format_currency(amount):
    """Formatea un número como pesos chilenos ($ 1.234)."""
    if amount is None: return "$ 0"
    return f"$ {int(amount):,}".replace(",", ".")

def format_date(dt, include_time=False):
    """Formatea un objeto datetime como cadena de texto."""
    if dt is None: return ""
    fmt = "%d/%m/%Y %H:%M" if include_time else "%d/%m/%Y"
    return dt.strftime(fmt)

def get_current_time():
    """Retorna la hora actual en formato de cadena."""
    return datetime.datetime.now().strftime("%H:%M")

def calculate_tip(subtotal, percentage=10):
    """Calcula la propina sugerida (10% predeterminado)."""
    return int(subtotal * (percentage / 100))
