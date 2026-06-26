class Service:
    @staticmethod
    def _number(value):
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    def max_steel(self, data):
        records = [record for record in data if self._number(record.steel) is not None]
        if not records:
            return "Нет записей с заполненным значением стали"
        return max(records, key=lambda record: self._number(record.steel))

    def oil_more_than_1(self, data):
        return [
            record for record in data
            if self._number(record.oil) is not None and self._number(record.oil) > 1
        ]

    def coal_less_200(self, data):
        return [
            record for record in data
            if self._number(record.coal) is not None and self._number(record.coal) < 200
        ]

 
  