# Module: Introduction to natural language processing concepts (introduction-language)

## Common text analysis jobs
Language detection (usually step one), key term extraction, entity detection (people, places, dates, organisations), PII detection and redaction, text classification (spam or not), sentiment analysis (positive, neutral, negative), summarization.

## Tokenization and clean-up options
- Tokenize the corpus (the body of text) into tokens with numeric IDs, then count them.
- **Normalization**: lower-case, strip punctuation. Faster, but can lose meaning ("Mr Banks" vs "banks").
- **Stop word removal**: drop "the", "a", "it".
- **N-grams**: keep multi-word phrases together (bigram, trigram).
- **Stemming**: chop endings (powering, powered -> power). Crude.
- **Lemmatization**: reduce to the real dictionary form using rules (running -> run).
- **POS tagging**: label nouns, verbs, adjectives by context.

## Statistical techniques (the older toolbox)
- **Frequency analysis**: most-used terms hint at the topic of one document.
- **TF-IDF**: scores a word high when it is frequent in this document but rare across the collection. Words that appear in every document score zero. Use it to tell similar documents apart. Formula: tf × log(N / documents containing the term).
- **Bag of words + Naive Bayes**: word counts as features for a probabilistic classifier. Classic spam filter and simple sentiment model.
- **TextRank**: graph of sentences linked by similarity, ranked like PageRank; top sentences form an extractive summary. Can also rank words for keywords.
- **Extractive vs abstractive summary**: extractive picks existing sentences; abstractive writes new wording (what LLMs do).

## Semantic models (the modern toolbox)
- Word2Vec and GloVe introduced dense word vectors; attention-based models (the GPT family) made them contextual.
- Similar meanings point in similar directions; cosine similarity measures it (dog vs cat high, dog vs tree low, so tree is the odd one out).
- Vector arithmetic captures relationships: dog + young ≈ puppy; kitten − puppy + dog ≈ cat. In practice you look for the nearest vector, not an exact match.
- Uses: extractive summaries (sentences closest to the document vector), keywords (words closest to the document vector), named entity recognition (fine-tuned models), classification (document vectors compared with category examples).

## Knowledge-check facts
- Tokenization breaks text into smaller units for analysis.
- TF-IDF measures a word's importance in one document relative to the whole collection (not Naive Bayes, not Word2Vec).
- Embedding vectors capture semantic relationships between tokens across many dimensions.

Sources: https://learn.microsoft.com/en-us/training/modules/introduction-language/ (units 1 to 6)
These notes summarize Microsoft Learn content as of December 2026.
