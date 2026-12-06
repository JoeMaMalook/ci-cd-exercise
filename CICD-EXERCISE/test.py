from main import SalaryCalc


class TestSalaryCalc:
    def test_getters(self):
        calc = SalaryCalc(per_hour=50, expense=1000, monthly_hours=160)
        assert calc.get_per_hour() == 50
        assert calc.get_expense() == 1000
        assert calc.get_monthly_hours() == 160

    def test_calculate_net(self):
        calc = SalaryCalc(per_hour=50, expense=1000, monthly_hours=160)
        assert calc.calculate_net() == 7000

    def test_create_table(self):
        calc = SalaryCalc(per_hour=40, expense=500, monthly_hours=100)
        df = calc.create_table()
        assert len(df) == 5
        assert (
            df.loc[df["Component"] == "Net Salary", "Value"].values[0] == 3500
        )
