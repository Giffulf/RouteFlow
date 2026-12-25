import unittest
from routeflow.app import Application


class IncidentRF02Tests(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_incident_02_stale_quote_after_tariff_update(self):
        # 1. Рассчитать стоимость standard-доставки для north, 2 кг
        initial = self.app.quotes.quote("north", 2, "standard")

        # 2. Проверить, что начальная стоимость равна 200 (100 * 2 * 1)
        self.assertEqual(
            initial,
            200,
            "Начальная стоимость north/2 кг standard должна быть 200",
        )

        # 3. Изменить тариф зоны north со 100 до 150
        self.app.tariffs.update("north", 150)

        # 4. Повторно рассчитать стоимость для тех же параметров
        updated = self.app.quotes.quote("north", 2, "standard")

        # 5. Проверить, что новая стоимость равна 300 (150 * 2 * 1)
        self.assertEqual(
            updated,
            300,
            "После обновления тарифа north до 150 стоимость north/2 кг standard должна быть 300",
        )


if __name__ == "__main__":
    unittest.main()