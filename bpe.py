import re

# ============================================================
# Corpus de treinamento conforme especificado no enunciado
# ============================================================
vocab = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}


def get_stats(vocab):
    """
    Recebe um dicionário de vocabulário (palavra separada por espaços -> frequência)
    e retorna um dicionário com a frequência de cada par adjacente de símbolos.
    """
    pairs = {}
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i + 1])
            pairs[pair] = pairs.get(pair, 0) + freq
    return pairs


def merge_vocab(pair, v_in):
    """
    Recebe um par de símbolos e o vocabulário atual.
    Substitui todas as ocorrências isoladas desse par pela versão fundida
    e retorna o novo vocabulário.

    Nota: a expressão regular abaixo foi gerada com auxílio de IA generativa
    (Claude - Anthropic) e revisada pelo autor para garantir que a substituição
    ocorra apenas em pares isolados (delimitados por espaço ou borda de string),
    evitando fusões parciais incorretas.
    """
    v_out = {}
    bigram = re.escape(' '.join(pair))
    pattern = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
    replacement = ''.join(pair)
    for word in v_in:
        new_word = pattern.sub(replacement, word)
        v_out[new_word] = v_in[word]
    return v_out