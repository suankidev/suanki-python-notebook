class PipelineError(Exception):
    """Base exception for all data pipeline errors."""

    pass


class SchemaMismatchError(PipelineError):
    """Raised when a field fails type coercion or schema validation."""

    def __init__(self, field_name: str, expected_type: str, actual_value: object):
        self.field_name = field_name
        self.expected_type = expected_type
        self.actual_value = actual_value
        message = (
            f"Field '{field_name}' expected {expected_type}, "
            f"got {type(actual_value).__name__} ({actual_value!r})"
        )
        super().__init__(message)


def parse_price(record: dict) -> int:
    raw_value = record.get("price")
    try:
        return int(raw_value)
    except (ValueError, TypeError) as err:
        # 'from err' preserves the original traceback for debugging
        raise SchemaMismatchError(
            field_name="price",
            expected_type="int",
            actual_value=raw_value,
        ) from err


try:
    parse_price({"price": "invalid_num"})
except SchemaMismatchError as e:
    print(f"Caught specific error: {e}")
    print(f"Metadata -> field={e.field_name}, expected={e.expected_type}")
except PipelineError as e:
    print(f"Caught general pipeline error: {e}")