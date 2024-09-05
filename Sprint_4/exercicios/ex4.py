def calcular_valor_maximo(operadores, operandos) -> float:
    def aplicar_operacao(op, par):
        a, b = par
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            return a / b
        elif op == '%':
            return a % b

    resultados = map(lambda x: aplicar_operacao(x[0], x[1]), zip(operadores, operandos))
    
    return max(resultados)