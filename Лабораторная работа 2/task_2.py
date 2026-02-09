salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен
total_spent = 0

for i in range(months):
    if i != 0:
        spend *= 1 + increase
    total_spent += spend

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", int(total_spent - salary * months))


