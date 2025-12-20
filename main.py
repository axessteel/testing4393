"""
program.py
Простая программа на Python для демонстрации работы с GitHub
"""

def calculator():
    """Простой калькулятор с четырьмя операциями"""
    print("=== ПРОСТОЙ КАЛЬКУЛЯТОР ===")
    
    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))
        operation = input("Выберите операцию (+, -, *, /): ")
        
        if operation == '+':
            result = num1 + num2
            print(f"Результат: {num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"Результат: {num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"Результат: {num1} * {num2} = {result}")
        elif operation == '/':
            if num2 != 0:
                result = num1 / num2
                print(f"Результат: {num1} / {num2} = {result}")
            else:
                print("Ошибка: деление на ноль!")
        else:
            print("Неверная операция!")
            
    except ValueError:
        print("Ошибка: введите числа корректно!")

def analyze_text():
    """Анализ введенного текста"""
    print("\n=== АНАЛИЗ ТЕКСТА ===")
    text = input("Введите текст для анализа: ")
    
    print(f"\nСтатистика текста:")
    print(f"Длина текста: {len(text)} символов")
    print(f"Количество слов: {len(text.split())}")
    print(f"Текст в верхнем регистре: {text.upper()}")
    print(f"Текст в нижнем регистре: {text.lower()}")

def main():
    """Основная функция программы"""
    print("ДЕМОНСТРАЦИОННАЯ ПРОГРАММА ДЛЯ GITHUB")
    print("=====================================\n")
    
    while True:
        print("\nВыберите действие:")
        print("1. Калькулятор")
        print("2. Анализ текста")
        print("3. Выход")
        
        choice = input("Ваш выбор (1-3): ")
        
        if choice == '1':
            calculator()
        elif choice == '2':
            analyze_text()
        elif choice == '3':
            print("Выход из программы. До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()