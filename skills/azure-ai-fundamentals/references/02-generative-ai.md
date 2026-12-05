# Module: Fundamentals of generative AI (fundamentals-generative-ai)

## How an LLM works, in the order you explain it
1. **Predictive text on steroids.** The model continues a prompt by repeatedly guessing the most likely next piece of text. It knows which earlier words matter most for the next one ("heard" and "dog" point to "bark").
2. **Tokens.** Text is cut into tokens: words, parts of words ("un" in unlikely), punctuation. Each token gets a number. Modern vocabularies hold hundreds of thousands of tokens. Practical point for clients: pricing and context limits are counted in tokens, not words.
3. **Vectors and embeddings.** Each token becomes a list of numbers. Training reshapes those numbers so tokens used in similar contexts point in similar directions. The trained vectors are called embeddings. "Dog" and "puppy" end up close, "skateboard" far away. Closeness is measured with cosine similarity. Real models use thousands of dimensions.
4. **Transformer.** The architecture behind it. An encoder builds contextual embeddings; a decoder predicts the next token. Order matters, so a positional encoding tells the model where each token sits in the sequence.
5. **Attention.** For each token the model weighs how much every surrounding token influences it. Multi-head attention looks at several aspects in parallel. In training the decoder uses masked attention: it only sees tokens before the one it is predicting, compares its guess with the real next token and adjusts its weights.
6. **Generation loop.** Predict a token, append it, predict again, until the model predicts the end.

## Prompts
- **System prompt**: set by the app; defines behaviour, tone and limits.
- **User prompt**: the actual question or instruction.
- **Conversation history**: apps resend earlier turns (often summarized) so follow-ups make sense. The model itself has no memory between calls.
- **RAG**: fetch relevant company documents and add them to the prompt so the answer is grounded (see 07-rag-fundamentals.md).
- Better prompts: be clear and specific, give context (topic, audience, format), show an example, ask for structure (bullets, table).

## Agents and multi-agent systems
Model (brain) + instructions (job description) + tools (knowledge and action). Several specialist agents can collaborate, one gathers, one analyses, one acts, coordinating through prompts.

## Knowledge-check facts
- LLM = AI model designed to generate human-like text.
- Tokenization = breaking text into smaller units.
- Embeddings = vector representations of tokens that capture meaning.
- Attention layer = examines how each token relates to the tokens around it.
- System prompt = gives the model context and instructions.
- Agent = AI system that performs tasks on behalf of a user.

Sources: https://learn.microsoft.com/en-us/training/modules/fundamentals-generative-ai/ (units 1, 3, 6, 7, 7a, 8, 9)
These notes summarize Microsoft Learn content as of December 2026.
