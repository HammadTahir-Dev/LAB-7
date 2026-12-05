import pytest

from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_stock_existing_item():
    assert add_stock({"pen": 3}, "pen", 2) == {"pen": 5}


@pytest.mark.core
def test_add_stock_new_item():
    assert add_stock({}, "book", 4) == {"book": 4}


@pytest.mark.core
def test_remove_stock():
    assert remove_stock({"pen": 5}, "pen", 2) == {"pen": 3}


def test_remove_stock_cannot_exceed_held_quantity():
    with pytest.raises(ValueError):
        remove_stock({"pen": 1}, "pen", 2)


def test_remove_missing_item():
    with pytest.raises(ValueError):
        remove_stock({}, "pen", 1)


def test_low_stock():
    assert low_stock({"pen": 2, "book": 8, "eraser": 0}, 3) == ["pen", "eraser"]
