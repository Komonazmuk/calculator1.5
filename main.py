#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def calculate(expression):
    """Вычисляет математическое выражение"""
    try:
        return eval(expression)
    except Exception as e:
        return f"Ошибка: {e}"


def main():
    """Основная функция калькулятора"""
    print("=" * 40)
    print("        КАЛЬКУЛЯТОР")
    print("=" * 40)
    print("\nДоступные операции:")
    print("  + : сложение")
    print("  - : вычитание")
    print("  * : умножение")
    print("  / : деление")
    print("  ** : возведение в степень")
    print("  // : целое деление")
    print("  % : остаток от деления")
    print("  exit : выход из калькулятора")
    print("-" * 40)
    
    while True:
        try:
            user_input = input("\nВведите выражение: ").strip()
            
            if user_input.lower() == 'exit':
                print("\nСпасибо за использование калькулятора!")
                break
            
            if not user_input:
                print("Пожалуйста, введите выражение")
                continue
            
            result = calculate(user_input)
            print(f"Результат: {result}")
            
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    main()
