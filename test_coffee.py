import unittest
from coffee import (
    get_price,
    calculate_order_total,
    apply_student_discount,
    validate_order,
    get_menu_items,
    format_receipt,
    MENU,
)


class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_cappuccino_price(self):
        self.assertEqual(get_price("cappuccino"), 250)

    def test_latte_price(self):
        self.assertEqual(get_price("latte"), 220)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_whitespace_name(self):
        with self.assertRaises(ValueError):
            get_price("   ")

    def test_non_string_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_case_insensitive(self):
        self.assertEqual(get_price("ESPRESSO"), 150)
        self.assertEqual(get_price("Latte"), 220)

    def test_tea_price(self):
        self.assertEqual(get_price("tea"), 100)


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_single_item(self):
        self.assertAlmostEqual(calculate_order_total([("espresso", 1)]), 150.0)

    def test_multiple_items(self):
        items = [("espresso", 2), ("latte", 1)]
        self.assertAlmostEqual(calculate_order_total(items), 150*2 + 220)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            calculate_order_total([])

    def test_invalid_item_format(self):
        with self.assertRaises(ValueError):
            calculate_order_total([("espresso",)])

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total([("espresso", 0)])

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total([("espresso", -1)])

    def test_unknown_drink_in_order(self):
        with self.assertRaises(ValueError):
            calculate_order_total([("unknown", 1)])

    def test_float_quantity(self):
        self.assertAlmostEqual(calculate_order_total([("tea", 1.5)]), 150.0)


class ApplyStudentDiscountTestCase(unittest.TestCase):
    def test_student_discount_default(self):
        self.assertAlmostEqual(apply_student_discount(200), 180.0)

    def test_non_student(self):
        self.assertAlmostEqual(apply_student_discount(200, is_student=False), 200.0)

    def test_custom_discount(self):
        self.assertAlmostEqual(apply_student_discount(100, discount_rate=0.2), 80.0)

    def test_zero_total(self):
        self.assertAlmostEqual(apply_student_discount(0), 0.0)

    # Эти тесты упадут до исправления (нет проверки)
    def test_negative_total(self):
        with self.assertRaises(ValueError):
            apply_student_discount(-100)

    def test_invalid_discount_rate(self):
        with self.assertRaises(ValueError):
            apply_student_discount(100, discount_rate=1.5)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            apply_student_discount(100, discount_rate=-0.1)


class ValidateOrderTestCase(unittest.TestCase):
    def test_valid_order(self):
        self.assertTrue(validate_order([("espresso", 1)]))

    def test_invalid_order(self):
        self.assertFalse(validate_order([("unknown", 1)]))

    def test_empty_order(self):
        self.assertFalse(validate_order([]))

    def test_with_student_id(self):
        # После доработки должно проверять student_id
        self.assertTrue(validate_order([("latte", 1)], student_id="504584"))


class GetMenuItemsTestCase(unittest.TestCase):
    def test_menu_not_empty(self):
        self.assertTrue(len(get_menu_items()) > 0)

    def test_contains_espresso(self):
        self.assertIn("espresso", get_menu_items())

    def test_all_keys(self):
        self.assertEqual(set(get_menu_items()), set(MENU.keys()))


class FormatReceiptTestCase(unittest.TestCase):
    def test_simple_receipt(self):
        receipt = format_receipt([("espresso", 1)], 150)
        self.assertIn("espresso", receipt)
        self.assertIn("150", receipt)
        self.assertIn("Итого", receipt)

    def test_with_discount(self):
        receipt = format_receipt([("latte", 1)], 198, discount=22)
        self.assertIn("Скидка", receipt)
        self.assertIn("198", receipt)

    def test_empty_items_raises(self):
        with self.assertRaises(ValueError):
            format_receipt([], 0)

    def test_negative_total_raises(self):
        with self.assertRaises(ValueError):
            format_receipt([("tea", 1)], -10)


if __name__ == "__main__":
    unittest.main()

