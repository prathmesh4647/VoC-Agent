# Problem
Automakers get owner feedback scattered across YouTube comments and Reddit.
Sentiment charts show polarity but not WHICH subsystem is failing, how
complaints differ by medium, or which verbatim quotes prove it.

# Goal
An agent that answers questions like "What do Nexon DCT owners complain
about most?" with counts, trends and verbatim cited quotes.

# Success metrics
- Tagging accuracy >= 80% on a 100-post hand-labelled gold set
- Retrieval recall@5 >= 70% on 20 test questions
- 100% of quoted text found verbatim in the source
- Runs fully offline on a 8GB laptop (3B model)

# Out of scope (v1)
Real-time scraping, text-to-SQL, alerting, multi-language beyond Hinglish