class CreationLogMixin:
    """Печатает имя класса и значения полей при создании объекта."""

    _repr_fields: tuple[str, ...] = ()

    def __init__(self) -> None:
        super().__init__()
        print(repr(self))

    def __repr__(self) -> str:
        values = ", ".join(repr(getattr(self, field)) for field in self._repr_fields)
        return f"{type(self).__name__}({values})"
