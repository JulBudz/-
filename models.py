class CountryRecord:
    NUMERIC_FIELDS = {"steel", "coal", "oil"}

    def __init__(self, region, country, steel, coal, oil):
        self.region = self._normalize_text(region)
        self.country = self._normalize_text(country)
        self.steel = self._normalize_number(steel)
        self.coal = self._normalize_number(coal)
        self.oil = self._normalize_number(oil)

    @staticmethod
    def _normalize_text(value):
        if value is None:
            return ""
        return str(value).strip()

    @staticmethod
    def _normalize_number(value):
        if value is None:
            return ""

        value = str(value).strip().replace(",", ".")
        if value == "":
            return ""

        return float(value)

    def set_field(self, field_name, value):
        if field_name not in ("region", "country", "steel", "coal", "oil"):
            raise ValueError(f"Неизвестное поле: {field_name}")

        if field_name in self.NUMERIC_FIELDS:
            value = self._normalize_number(value)
        else:
            value = self._normalize_text(value)

        setattr(self, field_name, value)

    def to_csv_row(self):
        return [self.region, self.country, self.steel, self.coal, self.oil]

    def __str__(self):
        return f"{self.region} | {self.country} | Steel:{self.steel} Coal:{self.coal} Oil:{self.oil}"