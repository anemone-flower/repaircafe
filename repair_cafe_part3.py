# === Stage 3: Хранилище в памяти ===
# Project: RepairCafe
import uuid


class Request:
    """Заявка на ремонт устройства.

    Поля:
        id       - уникальный идентификатор заявки (str)
        device   - описание устройства (str)
        fault    - описание неисправности (str)
        master   - имя мастера, которому поручен ремонт (str)
        date     - дата заявки (str, формат YYYY-MM-DD)
    """

    def __init__(self, device, fault, master, date):
        self.id = uuid.uuid4().hex
        self.device = device
        self.fault = fault
        self.master = master
        self.date = date

    def __repr__(self):
        return (
            f"Request(id={self.id!r}, device={self.device!r}, "
            f"fault={self.fault!r}, master={self.master!r}, date={self.date!r})"
        )

    def __eq__(self, other):
        return isinstance(other, Request) and self.id == other.id

    def to_dict(self):
        return {
            "id": self.id,
            "device": self.device,
            "fault": self.fault,
            "master": self.master,
            "date": self.date,
        }


class RequestStorage:
    """Хранилище заявок в памяти.

    Предоставляет:
        add(request)        - добавление заявки
        get_by_id(request_id) - получение заявки по идентификатору
        list_requests()     - список всех заявок
    """

    def __init__(self):
        self._items = {}

    def add(self, request):
        self._items[request.id] = request
        return request

    def get_by_id(self, request_id):
        return self._items.get(request_id)

    def list_requests(self):
        return list(self._items.values())
