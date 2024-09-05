from functools import reduce

def calcula_saldo(lancamentos) -> float:
    valores_mapeados = map(lambda x: x[0] if x[1] == 'C' else -x[0], lancamentos)
    
    saldo_final = reduce(lambda acc, val: acc + val, valores_mapeados)
    
    return saldo_final

