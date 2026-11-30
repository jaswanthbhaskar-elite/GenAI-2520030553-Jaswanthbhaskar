# Week 8 – Scaled Dot-Product Attention and Multi-Head Attention

## Objective

To implement Scaled Dot-Product Attention and Multi-Head Attention from scratch using PyTorch and understand how attention mechanisms work in Transformer architectures.

## Technologies Used

- Python
- PyTorch
- Math module

## Implementation

### 1. Scaled Dot-Product Attention

Implemented the attention mechanism using Query (Q), Key (K), and Value (V) matrices.

The following operations are performed:

1. Calculate attention scores using Q multiplied by the transpose of K.
2. Scale the scores by dividing them by the square root of the key dimension.
3. Apply a causal mask when required.
4. Apply Softmax to obtain attention weights.
5. Multiply attention weights with the Value matrix to generate the output.

**Formula:**

Attention(Q, K, V) = Softmax(QKᵀ / √dₖ) V

### 2. Multi-Head Attention

Implemented a MultiHeadAttention class using PyTorch's `nn.Module`.

The implementation includes:

- Linear layers for Query, Key, and Value.
- Splitting embeddings into multiple attention heads.
- Applying Scaled Dot-Product Attention independently to each head.
- Combining the outputs of all attention heads.
- Applying a final linear projection.

### 3. Experimental Configuration

**Scaled Dot-Product Attention:**
- Batch size: 1
- Sequence length: 3
- Embedding dimension: 4

**Multi-Head Attention:**
- Batch size: 1
- Sequence length: 3
- Embedding dimension: 8
- Number of attention heads: 2
- Dimension per head: 4

### 4. Execution Results

The program executed successfully.

**Scaled Dot-Product Attention:**

| Parameter | Output Shape |
|---|---|
| Query | [1, 3, 4] |
| Key | [1, 3, 4] |
| Value | [1, 3, 4] |
| Attention Output | [1, 3, 4] |

**Multi-Head Attention:**

| Parameter | Output Shape |
|---|---|
| Input | [1, 3, 8] |
| Attention Weights | [1, 2, 3, 3] |
| Final Output | [1, 3, 8] |

### 5. How to Run

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python main.py
```

### 6. Outcome

Successfully implemented Scaled Dot-Product Attention and Multi-Head Attention using PyTorch.

Understood how Query, Key, and Value matrices are used to calculate attention scores, generate attention weights, and produce attention outputs. Also understood how multiple attention heads process information in parallel and combine their outputs.

## Conclusion

This practical demonstrates the fundamental attention mechanisms used in Transformer architectures and provides a hands-on understanding of how multi-head attention works.