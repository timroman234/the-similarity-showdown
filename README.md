# The Similarity Showdown

An interactive educational Streamlit app that teaches how three vector distance/similarity metrics — **Euclidean Distance**, **Cosine Similarity**, and **Dot Product** — interpret the same 2D vector data differently.

## Quick Start

```bash
uv sync
uv run streamlit run app.py
```

## Scenarios

| # | Name | Domain | Winner | Key Lesson |
|---|------|--------|--------|------------|
| 1 | The Word Search | NLP | Cosine | Ignores document length; same topic proportions = perfect match |
| 2 | The Shopping Cart | E-commerce | Cosine | Identical taste profiles despite different purchase volumes |
| 3 | The Recommendation Engine | RecSys | Dot Product | Captures both direction AND intensity of preference |
| 4 | The Game Map | Gaming | Euclidean | Actual spatial distance for range queries |

## How It Works

1. Select a scenario from the sidebar
2. Click **Run Analysis** to watch all three metrics calculate step-by-step
3. Each metric gets an animated SVG visualization showing its geometric interpretation
4. A verdict reveals which metric is most appropriate for that domain
5. An insight box explains the educational takeaway

## Tech Stack

- Python 3.12+, Streamlit, pure SVG with CSS animations
- IBM Carbon Design styling
- No external math libraries (stdlib `math` only)
