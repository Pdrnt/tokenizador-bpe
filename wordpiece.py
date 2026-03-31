from transformers import AutoTokenizer


def explorar_wordpiece():
    """
    Instancia o tokenizador multilíngue do BERT e segmenta
    a frase de teste definida no enunciado.
    """
    print("=" * 55)
    print("TAREFA 3 - WordPiece com BERT Multilíngue")
    print("=" * 55)

    tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")

    frase = "Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."
    tokens = tokenizer.tokenize(frase)

    print(f"\nFrase: {frase}")
    print(f"\nTokens resultantes:\n{tokens}")
    print(f"\nTotal de tokens: {len(tokens)}")