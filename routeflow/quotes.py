class QuoteService:
    def __init__(self, tariffs):
        self.tariffs = tariffs
        self._recent = {}
        self._tariff_version = None

    def quote(self, zone, weight, service):
        if self._tariff_version != self.tariffs._version:
            self._recent.clear()
            self._tariff_version = self.tariffs._version
        route = (zone, weight, service)
        if route not in self._recent:
            base = self.tariffs.calculate(zone, weight, service)
            if weight >= 10:
                base = base * 9 // 10
            self._recent[route] = base
        return self._recent[route]

    def refresh(self):
        self._recent.clear()
