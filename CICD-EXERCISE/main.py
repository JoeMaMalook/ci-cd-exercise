# pip install pandas השתמשתי בזה
import pandas as pd


class SalaryCalc:
    def __init__(self, per_hour, expense, monthly_hours):
        self._per_hour = per_hour
        self._expense = expense
        self._monthly_hours = monthly_hours

    def get_per_hour(self):
        return self._per_hour

    def get_expense(self):
        return self._expense

    def get_monthly_hours(self):
        return self._monthly_hours

    def calculate_net(self):
        return (self._per_hour * self._monthly_hours) - self._expense

    def create_table(self):
        gross = self._per_hour * self._monthly_hours
        data = {
            "Component": ["Hourly Rate",
                          "Monthly Hours",
                          "Gross Salary",
                          "Expenses",
                          "Net Salary"],
            "Value": [self._per_hour,
                      self._monthly_hours,
                      gross, -self._expense,
                      self.calculate_net()]
        }
        return pd.DataFrame(data)


if __name__ == '__main__':
    rate = float(input("hourly rate:"))
    hours = float(input("hours in month:"))
    exp = float(input("monthly expenses:"))

    calc = SalaryCalc(rate, exp, hours)
    print(f"cleaned salary{calc.calculate_net()}")
    print(f"cleaned salary{calc.create_table()}")
