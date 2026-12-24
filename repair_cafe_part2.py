# === Stage 2: Проверка полей ===
# Project: RepairCafe
import datetime


def normalize_device(text):
    text = text.strip()
    if not text:
        return ""
    words = text.split()
    return " ".join(word.capitalize() for word in words)


def normalize_fault(text):
    text = text.strip()
    if not text:
        return ""
    first_word = text[:1].upper()
    rest = text[1:].strip()
    return first_word + rest


def normalize_date(text):
    text = text.strip()
    if not text:
        return ""
    for layout in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.datetime.strptime(text, layout).strftime("%d.%m.%Y")
        except ValueError:
            continue
    return ""


def normalize_master(text):
    text = text.strip()
    if not text:
        return ""
    words = text.split()
    if len(words) == 1:
        return words[0].capitalize()
    if len(words) == 2:
        return words[0].capitalize() + " " + words[1].lower()
    return " ".join(words)


class ApplicationError(Exception):
    pass


class InvalidRequest(ApplicationError):
    pass


class RequestValidator:
    DEVICE_REQUIRED = "Устройство не может быть пустым."
    FAULT_REQUIRED = "Необходимость описать неисправность."
    MASTER_REQUIRED = "Укажите мастера, который будет выполнять ремонт."
    DATE_REQUIRED = "Дата ремонта обязательна."
    INVALID_DATE = "Дата не распознана. Используйте формат ДД.ММ.ГГГГ."

    def __init__(self):
        self.errors = []

    def validate_device(self, value):
        normalized = normalize_device(value)
        if not normalized:
            self.errors.append(self.DEVICE_REQUIRED)
            return ""
        return normalized

    def validate_fault(self, value):
        normalized = normalize_fault(value)
        if not normalized:
            self.errors.append(self.FAULT_REQUIRED)
            return ""
        return normalized

    def validate_master(self, value):
        normalized = normalize_master(value)
        if not normalized:
            self.errors.append(self.MASTER_REQUIRED)
            return ""
        return normalized

    def validate_date(self, value):
        normalized = normalize_date(value)
        if not normalized:
            self.errors.append(self.DATE_REQUIRED)
            return ""
        if value and not datetime.datetime.strptime(normalized, "%d.%m.%Y").day:
            return normalized
        return normalized

    def validate_all(self, device, fault, master, date):
        self.errors = []
        self.validate_device(device)
        self.validate_fault(fault)
        self.validate_master(master)
        self.validate_date(date)
        return self.errors

    def get_first_error(self):
        return self.errors[0] if self.errors else ""
