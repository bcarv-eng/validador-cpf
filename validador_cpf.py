# validador_cpf.py
# Algoritmo de validação matemática de CPF
# Desenvolvido por Barbara Carvalho

def limpar_cpf(cpf_bruto):
    """Remove caracteres não numéricos da string fornecida."""
    return ''.join(c for c in cpf_bruto if c.isdigit())

def calcular_digito(cpf_parcial, peso_inicial):
    """
    Calcula um dígito verificador com base nos dígitos fornecidos.
    cpf_parcial: string contendo 9 ou 10 dígitos.
    peso_inicial: 10 para o primeiro dígito, 11 para o segundo.
    """
    soma = 0
    for indice, digito in enumerate(cpf_parcial):
        soma += int(digito) * (peso_inicial - indice)
    resto = soma % 11
    digito_calculado = 11 - resto
    return 0 if digito_calculado >= 10 else digito_calculado

def validar_cpf(cpf_entrada):
    """Retorna True se o CPF for válido; caso contrário, False."""
    cpf_numerico = limpar_cpf(cpf_entrada)

    if len(cpf_numerico) != 11:
        print("Erro: o CPF deve conter exatamente 11 dígitos.")
        return False

    if cpf_numerico == cpf_numerico[0] * 11:
        print("Erro: CPF com todos os dígitos iguais é inválido.")
        return False

    base = cpf_numerico[:9]
    digito1_informado = int(cpf_numerico[9])
    digito2_informado = int(cpf_numerico[10])

    digito1_calculado = calcular_digito(base, 10)
    digito2_calculado = calcular_digito(base + str(digito1_calculado), 11)

    print(f"\nCPF analisado: {cpf_entrada}")
    print(f"Dígitos informados: {digito1_informado}{digito2_informado}")
    print(f"Dígitos calculados:  {digito1_calculado}{digito2_calculado}")

    return digito1_informado == digito1_calculado and digito2_informado == digito2_calculado

if __name__ == "__main__":
    print("=" * 45)
    print("VALIDADOR DE CPF".center(45))
    print("=" * 45)

    entrada = input("Digite o número do CPF: ")
    if validar_cpf(entrada):
        print("\nResultado: CPF VÁLIDO.")
    else:
        print("\nResultado: CPF INVÁLIDO.")

    input("\nPressione Enter para sair...")
