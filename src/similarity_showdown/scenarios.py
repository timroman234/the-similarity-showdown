"""Scenario data model and predefined scenarios."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    id: str
    name: str
    domain: str
    description: str
    vector_a: tuple[float, float]
    vector_b: tuple[float, float]
    label_a: str
    label_b: str
    axis_x: str
    axis_y: str
    winner: str
    lesson: str
    verdicts: dict[str, str]


SCENARIOS: dict[str, Scenario] = {
    "word_search": Scenario(
        id="word_search",
        name="The Word Search",
        domain="NLP / Document Similarity",
        description=(
            "Two documents discuss the same topic — one is a brief abstract, "
            "the other a full paper. Their word-frequency vectors point the "
            "same direction but differ in magnitude."
        ),
        vector_a=(1, 2),
        vector_b=(3, 6),
        label_a="Abstract",
        label_b="Full Paper",
        axis_x="Word Freq: 'neural'",
        axis_y="Word Freq: 'network'",
        winner="cosine",
        lesson=(
            "Cosine Similarity returns 1.0 (perfect match) because both "
            "vectors point in exactly the same direction. Document length "
            "doesn't matter — only the proportions of word usage."
        ),
        verdicts={
            "euclidean": "Misleading — penalizes the longer document despite identical topic",
            "cosine": "Winner! Correctly identifies identical topic proportions",
            "dot_product": "Biased by document length — longer doc inflates the score",
        },
    ),
    "shopping_cart": Scenario(
        id="shopping_cart",
        name="The Shopping Cart",
        domain="E-commerce / User Similarity",
        description=(
            "Two shoppers buy the same categories in the same ratio, but one "
            "is a bulk buyer (50x more). Are they similar customers?"
        ),
        vector_a=(1, 1),
        vector_b=(50, 50),
        label_a="Casual Buyer",
        label_b="Bulk Buyer",
        axis_x="Electronics",
        axis_y="Books",
        winner="cosine",
        lesson=(
            "Cosine Similarity sees through the volume difference. Both "
            "users have identical taste profiles (50/50 split), so cosine "
            "returns 1.0. Purchase volume is irrelevant to taste."
        ),
        verdicts={
            "euclidean": "Misleading — says users are 69.3 units apart despite identical taste",
            "cosine": "Winner! Correctly identifies identical taste profiles",
            "dot_product": "Biased — bulk buyer dominates the score (100 vs. 2)",
        },
    ),
    "recommendation": Scenario(
        id="recommendation",
        name="The Recommendation Engine",
        domain="Recommender Systems",
        description=(
            "Two users rate movies. User A is an enthusiastic rater (high scores), "
            "User B is moderate. Which metric best captures who to recommend to?"
        ),
        vector_a=(5, 1),
        vector_b=(4, 2),
        label_a="Enthusiast",
        label_b="Moderate Fan",
        axis_x="Action Rating",
        axis_y="Comedy Rating",
        winner="dot_product",
        lesson=(
            "Dot Product captures both preference direction AND intensity. "
            "It naturally rewards users who rate highly and agree, making it "
            "ideal for recommendation systems that value engagement."
        ),
        verdicts={
            "euclidean": "Too sensitive — small rating differences exaggerated to 1.41",
            "cosine": "Misses intensity — treats a 5-star and 3-star rater the same",
            "dot_product": "Winner! Captures both direction and enthusiasm (score: 22)",
        },
    ),
    "game_map": Scenario(
        id="game_map",
        name="The Game Map",
        domain="Gaming / Spatial Computing",
        description=(
            "Two characters stand on a 2D game map. How far apart are they? "
            "Only one metric answers this spatial question correctly."
        ),
        vector_a=(2, 8),
        vector_b=(7, 5),
        label_a="Warrior",
        label_b="Mage",
        axis_x="X Position",
        axis_y="Y Position",
        winner="euclidean",
        lesson=(
            "Euclidean Distance gives the actual straight-line distance "
            "between two points (5.83 units). For spatial queries like "
            "'Is the enemy in range?', this is the only metric that answers correctly."
        ),
        verdicts={
            "euclidean": "Winner! Gives the actual distance: 5.83 units",
            "cosine": "Irrelevant — angle between position vectors doesn't answer 'how far?'",
            "dot_product": "Meaningless for distance — 54 has no spatial interpretation",
        },
    ),
}
