import torch
import matplotlib.pyplot as plt
import seaborn as sns
from transformers import AutoTokenizer, AutoModel

# Model names
BERT_NAME = "bert-base-uncased"
GPT2_NAME = "gpt2"

# Attention visualization settings
LAYER_INDEX = -1
HEAD_INDEX = 0


# ----------------------- Load models --------------------------

def load_model(model_name):
    print(f"\nLoading {model_name} ...")
    tokenizer = AutoTokenizer.from_pretrained(model_name)

    # Eager attention ensures attention matrices are returned.
    model = AutoModel.from_pretrained(
        model_name,
        attn_implementation="eager"
    )
    model.eval()
    return tokenizer, model


# ----------------------- Extract attention --------------------

def get_attention(tokenizer, model, sentence):
    inputs = tokenizer(sentence, return_tensors="pt")

    with torch.no_grad():
        outputs = model(
            **inputs,
            output_attentions=True
        )

    tokens = tokenizer.convert_ids_to_tokens(
        inputs["input_ids"][0]
    )

    # Shape: (number of heads, sequence length, sequence length)
    attention = outputs.attentions[LAYER_INDEX][0]

    return tokens, attention


# ----------------------- Plot heatmap -------------------------

def plot_attention(attention, tokens, model_name, head_index):
    weights = attention[head_index].cpu().numpy()

    plt.figure(figsize=(max(10, len(tokens) * 0.8),
                        max(8, len(tokens) * 0.65)))

    sns.heatmap(
        weights,
        xticklabels=tokens,
        yticklabels=tokens,
        cmap="YlGnBu",
        annot=True,
        fmt=".2f",
        square=True,
        linewidths=0.4,
        vmin=0,
        vmax=1
    )

    plt.title(
        f"{model_name} | Layer {LAYER_INDEX} | Head {head_index}\n"
        "Actual post-softmax attention weights",
        fontsize=14
    )
    plt.xlabel("Key tokens (tokens being attended to)")
    plt.ylabel("Query tokens (tokens doing the attending)")
    plt.xticks(rotation=60, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.show()


# ----------------------- Main program -------------------------

def main():
    print("=" * 65)
    print("       BERT vs GPT-2: REAL ATTENTION VISUALIZATION")
    print("=" * 65)

    sentence = input(
        "\nEnter a sentence (press Enter for the default):\n> "
    ).strip()

    if not sentence:
        sentence = DEFAULT_SENTENCE

    bert_tokenizer, bert_model = load_model(BERT_NAME)
    gpt2_tokenizer, gpt2_model = load_model(GPT2_NAME)

    bert_tokens, bert_attention = get_attention(
        bert_tokenizer, bert_model, sentence
    )

    gpt2_tokens, gpt2_attention = get_attention(
        gpt2_tokenizer, gpt2_model, sentence
    )

    print("\nBERT tokens:")
    print(bert_tokens)
    print("\nGPT-2 tokens:")
    print(gpt2_tokens)

    print("\nAttention tensor shapes:")
    print("BERT:", tuple(bert_attention.shape))
    print("GPT-2:", tuple(gpt2_attention.shape))

    bert_head = min(HEAD_INDEX, bert_attention.shape[0] - 1)
    gpt2_head = min(HEAD_INDEX, gpt2_attention.shape[0] - 1)

    print("\nDisplaying BERT attention heatmap...")
    plot_attention(
        bert_attention, bert_tokens, "BERT", bert_head
    )

    print("\nDisplaying GPT-2 attention heatmap...")
    plot_attention(
        gpt2_attention, gpt2_tokens, "GPT-2", gpt2_head
    )

    print("\nClassroom observations:")
    print("1. BERT can attend to tokens on both sides.")
    print("2. GPT-2 can attend only to previous tokens and itself.")
    print("3. Each row contains attention weights that sum to 1.")
    print("4. Different attention heads can learn different patterns.")


if __name__ == "__main__":
    main()