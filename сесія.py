import math

def calculate_min_cost(n, m, a, b, c, k):
    cost_single = n * m * a
    
    cost_individual = n * b
    
    num_groups = math.ceil(n / k)
    cost_group = num_groups * c
    
    return min(cost_single, cost_individual, cost_group)


def main():
    n = int(input("Введіть кількість людей (n): "))
    m = int(input("Введіть кількість поїздок на людину (m): "))
    a = float(input("Введіть вартість одноразового квитка (a): "))
    b = float(input("Введіть вартість індивідуального безлімітного квитка (b): "))
    c = float(input("Введіть вартість групового безлімітного квитка (c): "))
    k = int(input("Введіть кількість людей для групового квитка (k): "))
    
    min_cost = calculate_min_cost(n, m, a, b, c, k)
    
    print(f"Мінімальна сумарна вартість квитків: {min_cost} грн")

if __name__ == "__main__":
    main()
