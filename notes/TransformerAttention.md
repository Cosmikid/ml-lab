# Transformer Attention

> TL;DR: Multi-head attention: Q, K, V projections, scaled dot-product, softmax, weighted sum. Multiple heads in parallel capture different relationship types. Introduced in "Attention Is All You Need" by Vaswani et al., 2017 (arXiv:1706.03762).


The attention mechanism allows a model to focus on different parts of the input
sequence when producing an output. In a transformer, every token attends to
every other token, weighted by a learned relevance score.

## Self-Attention

Self-attention computes three vectors for each token: Query (Q), Key (K), and
Value (V). The attention score between two tokens is the dot product of their
Q and K vectors, scaled by the square root of the dimension.

## Multi-Head Attention

Instead of one attention operation, the model runs multiple "heads" in parallel.
Each head learns different relationship patterns. The outputs are concatenated
and projected to produce the final result.

## Positional Encoding

Since attention is permutation-invariant, positional encodings are added to the
input embeddings to give the model information about token order.
