def twoSum(nums, target):
    mapa = {}

    for i in range(len(nums)):
        complemento = target - nums[i]

        if complemento in mapa:
            return [mapa[complemento], i]

        mapa[nums[i]] = i


# Entrada dos dados
nums = list(map(int, input("Digite os números separados por espaço: ").split()))
target = int(input("Digite o target: "))

# Chamada da função
resultado = twoSum(nums, target)

# Saída
print("Índices encontrados:", resultado)