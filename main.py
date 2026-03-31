from bpe import get_stats, merge_vocab, vocab
from wordpiece import explorar_wordpiece


def tarefa1():
    print("=" * 55)
    print("TAREFA 1 - O Motor de Frequências")
    print("=" * 55)

    stats = get_stats(vocab)
    contagem_es = stats[('e', 's')]

    print(f"Frequência do par ('e', 's'): {contagem_es}")
    print("Esperado: 9")

    assert contagem_es == 9, "ERRO: contagem do par ('e','s') está incorreta!"
    print("✔ Validação passou!\n")


def tarefa2():
    print("=" * 55)
    print("TAREFA 2 - Loop Principal de Treinamento (K=5)")
    print("=" * 55)

    # Copia o vocab para não modificar o original importado
    vocab_atual = dict(vocab)

    num_merges = 5
    for i in range(num_merges):
        stats = get_stats(vocab_atual)
        best_pair = max(stats, key=lambda p: stats[p])
        vocab_atual = merge_vocab(best_pair, vocab_atual)

        print(f"\nIteração {i + 1}:")
        print(f"  Par fundido : {best_pair}")
        print(f"  Vocabulário : {vocab_atual}")

    print("\n✔ Após 5 iterações é possível observar tokens como 'est</w>'.\n")


def tarefa3():
    explorar_wordpiece()


if __name__ == "__main__":
    tarefa1()
    tarefa2()
    tarefa3()