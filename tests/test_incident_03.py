import unittest
from routeflow.app import Application


class IncidentRF03Tests(unittest.TestCase):
    def setUp(self):
        self.app = Application()

    def test_incident_03_receipt_amount_changes_after_tariff_update(self):
        # 1. Создать стандартную доставку для зоны north, вес 2 кг
        order = self.app.bookings.confirm("north", 2, "standard")

        # 2. Проверить, что подтверждённая стоимость равна 200 (tarif 100 * 2 * 1)
        self.assertEqual(
            order["amount"],
            200,
            "Подтверждённая стоимость north/2 кг standard должна быть 200",
        )

        # 3. Изменить тариф зоны north на 150
        self.app.tariffs.update("north", 150)

        # 4. Сформировать квитанцию для ранее подтверждённой заявки
        receipt = self.app.receipts.receipt(order["number"])

        # 5. Проверить, что в квитанции осталась стоимость 200, а не 300
        self.assertEqual(
            receipt["amount"],
            200,
            "Стоимость в квитанции должна оставаться 200 (зафиксирована при подтверждении), "
            "а не пересчитываться по новому тарифу 150",
        )


if __name__ == "__main__":
    unittest.main()