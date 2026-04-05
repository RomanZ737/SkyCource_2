from typing import Any


def test_asb_db_connector_class(db_connector_abs_class: Any) -> None:
    assert db_connector_abs_class.search() == [{"id": 441945886}]
