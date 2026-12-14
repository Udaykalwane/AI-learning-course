import os


def site_info(request):
    number = "".join(ch for ch in os.getenv("WHATSAPP_OWNER_NUMBER", "") if ch.isdigit())
    return {"whatsapp_chat_number": number}