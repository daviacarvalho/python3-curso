"""
Validador de senha — resolucao comentada.

A estrategia aqui foi: cada regra vira uma funcao que retorna True/False.
Depois eu checo todas e mostro so as que falharam. Isso evita aquele
enorme de if/elif aninhado e deixa cada regra testavel isoladamente.
"""


def tem_minimo_oito(senha: str) -> bool:
    """Regra 1: tamanho minimo."""
    return len(senha) >= 8


def tem_maiuscula(senha: str) -> bool:
    """Regra 2: pelo menos uma letra de A a Z.

    `any()` percorre a string e devolve True assim que encontra
    um caractere que satisfaca a condicao. Mais limpo do que
    montar um loop com uma flag manual.
    """
    return any(caractere.isupper() for caractere in senha)


def tem_minuscula(senha: str) -> bool:
    """Regra 3: pelo menos uma letra de a a z. Mesma logica da anterior."""
    return any(caractere.islower() for caractere in senha)


def tem_numero(senha: str) -> bool:
    """Regra 4: pelo menos um digito 0-9."""
    return any(caractere.isdigit() for caractere in senha)


def tem_especial(senha: str) -> bool:
    """Regra 5: pelo menos um caractere que NAO seja letra nem numero.

    `.isalnum()` retorna True para letras e numeros. Entao `not isalnum()`
    e exatamente "nao-alfanumerico" = caractere especial.
    """
    return any(not caractere.isalnum() for caractere in senha)


def senha_e_forte(senha: str) -> tuple[bool, list[str]]:
    """Roda todas as regras e devolve (True/False, lista de regras que falharam).

    Usar uma lista de tuplas (funcao, mensagem) deixa facil adicionar,
    remover ou reordenar regras sem mexer na logica principal.
    """
    regras = [
        (tem_minimo_oito, "Minimo de 8 caracteres"),
        (tem_maiuscula, "Pelo menos uma letra maiuscula"),
        (tem_minuscula, "Pelo menos uma letra minuscula"),
        (tem_numero, "Pelo menos um numero"),
        (tem_especial, "Pelo menos um caractere especial"),
    ]

    falhas = [mensagem for funcao, mensagem in regras if not funcao(senha)]
    return (len(falhas) == 0, falhas)


def main() -> None:
    """Ponto de entrada: le a senha, valida, imprime o resultado."""
    senha = input("Digite sua senha: ")
    forte, falhas = senha_e_forte(senha)

    if forte:
        print("Senha forte!")
    else:
        print("Senha fraca. Regras que nao foram atendidas:")
        for mensagem in falhas:
            print(f"- {mensagem}")


# Esse `if` e um idiom classico do Python: garante que main() so roda
# quando o arquivo e executado diretamente, e nao quando importado
# por outro arquivo. Voce vai usar isso o tempo todo.
if __name__ == "__main__":
    main()
