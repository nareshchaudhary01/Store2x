from django.utils.crypto import get_random_string
import random

def generate_sku():
    return f"STX-{get_random_string(8).upper()}"

def generate_barcode():
    return "".join(str(random.randint(0, 9)) for _ in range(13))