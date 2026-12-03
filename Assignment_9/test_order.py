"""Unit tests for order.py using pytest."""

import pytest

from order import calculate_discount, calculate_gst, calculate_order_total


def test_normal_discount():
    assert calculate_discount(1000, 10) == 100.0


def test_zero_discount():
    assert calculate_discount(500, 0) == 0.0


def test_full_discount():
    assert calculate_discount(500, 100) == 500.0


def test_zero_price_discount():
    assert calculate_discount(0, 20) == 0.0


def test_negative_price_discount():
    with pytest.raises(ValueError):
        calculate_discount(-100, 10)


def test_negative_discount_percent():
    with pytest.raises(ValueError):
        calculate_discount(500, -5)


def test_discount_percent_above_100():
    with pytest.raises(ValueError):
        calculate_discount(500, 120)


def test_normal_gst_default_rate():
    assert calculate_gst(900) == 162.0


def test_gst_custom_rate():
    assert calculate_gst(1000, 5) == 50.0


def test_gst_negative_amount():
    with pytest.raises(ValueError):
        calculate_gst(-50)


def test_gst_negative_rate():
    with pytest.raises(ValueError):
        calculate_gst(100, -18)


def test_order_total_with_discount():
    # Price: 1000, 10% discount -> 900, 18% GST -> 162, Total -> 1062.0
    assert calculate_order_total(1000, 10) == 1062.0


def test_order_total_zero_discount():
    # Price: 500, 0% discount -> 500, 18% GST -> 90, Total -> 590.0
    assert calculate_order_total(500, 0) == 590.0


def test_order_total_negative_price():
    with pytest.raises(ValueError):
        calculate_order_total(-250, 10)


def test_order_total_invalid_discount():
    with pytest.raises(ValueError):
        calculate_order_total(500, 150)
