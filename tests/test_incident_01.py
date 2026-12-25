import unittest
from routeflow.app import Application


class IncidentRF01Tests(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_incident_01_different_delivery_types_same_zone_weight(self):
        standard = self.app.quotes.quote("north", 2, "standard")
        express = self.app.quotes.quote("north", 2, "express")

        self.assertEqual(
            standard,
            200,
            "Стоимость стандартной доставки north/2 кг должна быть 200 (100 * 2 * 1)",
        )
        self.assertEqual(
            express,
            400,
            "Стоимость экспресс-доставки north/2 кг должна быть 400 (100 * 2 * 2)",
        )


if __name__ == "__main__":
    unittest.main()