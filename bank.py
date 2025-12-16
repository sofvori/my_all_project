import sys
import re

def parse_transactions():
    # Паттерн для разбора строки
    pattern = r'"([^"]+)" - (\d+): ([+-])(\d+(?:\.\d+)?)'
    
    # Словарь: пользователь -> dict (счет -> остаток)
    users = {}
    
    # Чтение из stdin (можно перенаправить файл)
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        
        match = re.match(pattern, line)
        if not match:
            continue  # или можно вывести предупреждение
        
        name, account, sign, amount = match.groups()
        account = int(account)
        amount = float(amount)
        
        if sign == '-':
            amount = -amount
        
        # Добавляем пользователя, если его еще нет
        if name not in users:
            users[name] = {}
        
        # Обновляем баланс счета
        users[name][account] = users[name].get(account, 0.0) + amount
    
    # Вывод результатов
    for name in sorted(users.keys()):
        accounts = users[name]
        # Форматируем счета в порядке возрастания номеров
        account_strs = [f"{acc}: {int(bal) if bal.is_integer() else bal}" 
                        for acc, bal in sorted(accounts.items())]
        print(f'"{name}" - {", ".join(account_strs)}')

if name == "__main__":
    parse_transactions()