# Week 9 – BERT vs GPT-2: Real Attention Visualization

## Objective
To extract and visualize actual attention weights from pretrained BERT and GPT-2 Transformer models using PyTorch and Hugging Face Transformers.

## Technologies Used
- Python
- PyTorch
- Hugging Face Transformers
- Matplotlib
- Seaborn

## Models Used
- **BERT:** `bert-base-uncased`
- **GPT-2:** `gpt2`

## Implementation

The program performs the following tasks:

1. Loads pretrained BERT and GPT-2 models.
2. Tokenizes the input sentence using their respective tokenizers.
3. Extracts attention weights from the last Transformer layer.
4. Selects the first attention head for visualization.
5. Generates attention heatmaps using Seaborn.
6. Compares the attention patterns of both models.

## Key Concepts

### BERT
- Uses bidirectional self-attention.
- Can attend to tokens on both the left and right sides.
- Useful for understanding contextual relationships in text.

### GPT-2
- Uses causal (masked) self-attention.
- Can attend only to previous tokens and itself.
- Designed for autoregressive next-token prediction.

## Attention Visualization

The heatmaps represent actual post-softmax attention weights.

- X-axis: Key tokens (tokens being attended to).
- Y-axis: Query tokens (tokens doing the attending).
- Cell values: Attention weights between tokens.

Higher values indicate greater attention weight.

## Important Parameters
- Layer Index: `-1` (last Transformer layer)
- Head Index: `0` (first attention head)
- Attention implementation: `eager`

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python main.py
```

Enter a sentence when prompted. Press Enter to use the default sentence.

## Observations
1. BERT can attend to tokens on both sides.
2. GPT-2 can attend only to previous tokens and itself.
3. Each attention row contains weights that sum to approximately 1.
4. Different attention heads can learn different attention patterns.
5. BERT and GPT-2 may produce different tokenizations for the same sentence.

## Outcome
Successfully extracted and visualized real attention weights from pretrained BERT and GPT-2 models and compared their bidirectional and causal attention mechanisms.