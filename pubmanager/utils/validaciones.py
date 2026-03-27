import re

def validate_rut(rut):
    """
    Valida un RUT chileno (formato: 12.345.678-9 o 12345678-9).
    Retorna True si es válido, False en caso contrario.
    """
    rut = rut.replace(".", "").replace("-", "").upper()
    if not re.match(r"^\d{7,8}[0-9K]$", rut):
        return False

    body = rut[:-1]
    dv = rut[-1]

    try:
        reverted_body = map(int, reversed(body))
        factors = [2, 3, 4, 5, 6, 7]
        s = sum(d * factors[i % 6] for i, d in enumerate(reverted_body))
        calculated_dv = 11 - (s % 11)

        if calculated_dv == 11:
            calculated_dv = "0"
        elif calculated_dv == 10:
            calculated_dv = "K"
        else:
            calculated_dv = str(calculated_dv)

        return dv == calculated_dv
    except Exception:
        return False

def format_rut(rut):
    """Formatea un RUT a XX.XXX.XXX-X."""
    rut = rut.replace(".", "").replace("-", "").upper()
    if len(rut) < 2: return rut
    body = rut[:-1]
    dv = rut[-1]

    formatted_body = ""
    for i, char in enumerate(reversed(body)):
        if i > 0 and i % 3 == 0:
            formatted_body += "."
        formatted_body += char

    return formatted_body[::-1] + "-" + dv

def is_empty(text):
    """Verifica si un texto está vacío o solo contiene espacios."""
    return not text or text.strip() == ""
