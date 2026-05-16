"""
Sistema de gerenciamento de notas acadêmicas.
Calcula média, verifica aprovação e gera relatórios.
"""

def calcular_media(lista_notas):
    """
    Calcula a média das notas.

    Args:
        lista_notas (list of float): notas do aluno

    Returns:
        float: média calculada
    """
    return sum(lista_notas) / len(lista_notas)


def verificar_aprovacao(media_aluno, media_minima=7.0):
    """
    Verifica situação do aluno.

    Args:
        media_aluno (float)
        media_minima (float)

    Returns:
        str: Aprovado ou Reprovado
    """
    if media_aluno >= media_minima:
        return "Aprovado"
    return "Reprovado"


def gerar_relatorio(alunos):
    """
    Gera relatório acadêmico completo.

    Args:
        alunos (list): lista de dicionários com alunos
    """
    print("\n=== RELATÓRIO ACADÊMICO ===")

    for aluno in alunos:
        media = calcular_media(aluno["notas"])
        status = verificar_aprovacao(media)

        print(f"\nAluno: {aluno['nome']}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {status}")


alunos = [
    {"nome": "Ana", "notas": [8, 7, 9]},
    {"nome": "Bruno", "notas": [5, 6, 6]},
    {"nome": "Carla", "notas": [10, 9, 8]}
]

gerar_relatorio(alunos)