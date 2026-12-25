import unittest
from routeflow.app import Application


class RequirementRF04Tests(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_no_discount_below_threshold(self):
        result = self.app.quotes.quote("north", 9, "standard")
        self.assertEqual(result, 900)

    def test_discount_at_threshold(self):
        result = self.app.quotes.quote("north", 10, "standard")
        self.assertEqual(result, 900)

    def test_discount_above_threshold(self):
        result = self.app.quotes.quote("north", 11, "standard")
        self.assertEqual(result, 990)

    def test_discount_for_express_delivery(self):
        result = self.app.quotes.quote("north", 10, "express")
        self.assertEqual(result, 1800)

    def test_discount_for_south_zone(self):
        result = self.app.quotes.quote("south", 10, "standard")
        self.assertEqual(result, 720)

    def test_discount_rounding_down(self):
        self.app.tariffs.update("north", 99)
        result = self.app.quotes.quote("north", 11, "standard")
        self.assertEqual(result, 980)

    def test_confirmed_booking_stores_discounted_amount(self):
        order = self.app.bookings.confirm("north", 10, "standard")
        self.assertEqual(order["amount"], 900)

    def test_receipt_preserves_discount_after_tariff_update(self):
        order = self.app.bookings.confirm("north", 10, "standard")
        self.assertEqual(order["amount"], 900)
        self.app.tariffs.update("north", 150)
        receipt = self.app.receipts.receipt(order["number"])
        self.assertEqual(receipt["amount"], 900)

    def test_new_booking_uses_updated_tariff_and_discount(self):
        self.app.tariffs.update("north", 150)
        order = self.app.bookings.confirm("north", 10, "standard")
        self.assertEqual(order["amount"], 1350)

    def test_invalid_weight_still_rejected(self):
        with self.assertRaises(ValueError) as ctx:
            self.app.bookings.confirm("north", 0, "standard")
        self.assertEqual(str(ctx.exception), "invalid shipment")

        with self.assertRaises(ValueError) as ctx:
            self.app.bookings.confirm("north", -1, "standard")
        self.assertEqual(str(ctx.exception), "invalid shipment")


if __name__ == "__main__":
    unittest.main()