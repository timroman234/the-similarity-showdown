# Product Requirements Document: The Similariity Showdown

**Version:** 1.0
**Date:** 2026-03-30
**Status:** Draft

---

## 1. Product Overview

### 1.1 What Is It?

**The Similariity Showdown** is an interactive, educational web application that teaches students how three fundamental vector distance/similarity metrics -- **Euclidean Distance**, **Cosine Similarity**, and **Dot Product** -- interpret the same data differently. Students select a real-world "scenario," then watch animated, side-by-side visualizations of all three metrics calculating simultaneously, with a step-by-step activity log explaining each computation.

### 1.2 Why Build It?

Students learning about AI/ML (especially vector databases like Pinecone, Milvus, or Chroma) struggle with understanding _why_ different similarity metrics exist and _when_ to use each one. Raw formulas and textbook explanations don't convey the intuition. By showing the same data through three different "lenses" with animations and real-world context, students get the "aha!" moment -- for example, seeing that a short article and a long book about the same topic are "far apart" in Euclidean space but "identical" in Cosine space.

### 1.3 Prior Art / Inspiration

This application follows the architectural and design patterns established in **[The Decision Chamber](https://github.com/timroman234/the-decision-chamber)**, which uses a three-panel layout to show multiple AI agents debating a topic in real time. The Distance Lab replaces the AI agents with mathematical metrics and replaces text streaming with animated vector visualizations, but retains the same:

- Three-column side-by-side panel layout
- Generator-based event engine driving the UI
- Timestamped activity log in the sidebar
- IBM Carbon Design styling
- Python/Streamlit/uv stack

### 1.4 Key Difference from Decision Chamber

| Aspect       | Decision Chamber                  | The Distance Lab                   |
| ------------ | --------------------------------- | ---------------------------------- |
| Content      | LLM-generated text (OpenAI API)   | Pure math computation (no API)     |
| Flow         | Temporal (conversation over time) | Spatial (same data, three views)   |
| Panels show  | Streamed text from AI agents      | Animated SVG vector visualizations |
| Dependencies | streamlit, openai, python-dotenv  | streamlit only                     |

---

## 2. Target Users

- **Primary:** Students learning AI/ML fundamentals, particularly vector embeddings and similarity search
- **Secondary:** Instructors who want a live demo tool for classroom use
- **Tertiary:** Self-taught developers exploring how vector databases choose distance metrics

### 2.1 User Stories

1. As a student, I want to **select a real-world scenario** so I can see how distance metrics behave on data I can relate to.
2. As a student, I want to **watch each metric animate its calculation** so I understand the geometric meaning behind the formula.
3. As a student, I want to **see which metric "wins"** for a given scenario so I learn when to use each one.
4. As a student, I want to **read step-by-step calculation logs** so I can follow the math at my own pace.
5. As a student, I want to **reset and try different scenarios** so I can compare how the same metric behaves on different data.
6. As an instructor, I want to **run this locally** and project it for a classroom demo.

---

## 3. Functional Requirements

### 3.1 Scenario System

#### 3.1.1 Scenario Selection

- Sidebar dropdown listing all predefined scenarios
- On selection, display scenario description, domain tag, and vector labels
- "Run Analysis" button to start the animated calculation

#### 3.1.2 Predefined Scenarios

**Scenario 1: "The Word Search"**

- **Domain:** NLP / Document Similarity
- **Data:** Vector A = [1, 2] (short document), Vector B = [3, 6] (long document, same topic proportions)
- **Axis Labels:** "Term: 'machine'" / "Term: 'learning'"
- **Winner:** Cosine Similarity
- **Lesson:** Cosine ignores document length (magnitude) and correctly identifies that both documents discuss the same topic in the same proportions. Euclidean reports a distance of 6.71, making them seem very different. Dot product returns 15, which grows with document length -- confusing "longer" with "more similar."

**Scenario 2: "The Shopping Cart"**

- **Domain:** E-commerce / User Similarity
- **Data:** Vector A = [1, 1] (User A: 1 apple, 1 banana), Vector B = [50, 50] (User B: 50 of each)
- **Axis Labels:** "Apples Purchased" / "Bananas Purchased"
- **Winner:** Cosine Similarity
- **Lesson:** Both users have identical taste profiles (same ratio of apples to bananas). Cosine correctly returns 1.0 (perfect similarity). Euclidean reports 69.3 -- wildly misleading. Dot product returns 100, a large number that's hard to interpret as "similar."

**Scenario 3: "The Recommendation Engine"**

- **Domain:** Recommender Systems
- **Data:** Vector A = [5, 1] (User A: loves action, dislikes romance), Vector B = [4, 2] (User B: likes action, tolerates romance)
- **Axis Labels:** "Action Rating" / "Romance Rating"
- **Winner:** Dot Product
- **Lesson:** Dot product captures both direction AND intensity of preference -- it rewards users who feel strongly the same way. Cosine says the angle is tiny (~14 degrees, cos ~0.97), but ignores that User A has more extreme preferences. In recommendation systems where intensity matters, dot product is preferred.

**Scenario 4: "The Game Map"**

- **Domain:** Gaming / Spatial Computing
- **Data:** Vector A = [2, 8] (Player position), Vector B = [7, 5] (Enemy position)
- **Axis Labels:** "X Position" / "Y Position"
- **Winner:** Euclidean Distance
- **Lesson:** When asking "Is the enemy within attack range (6 units)?", Euclidean distance gives the answer you actually need: 5.83 units -- yes, they're in range! Cosine returns 0.87, telling you "they're at a similar angle from the origin" -- completely useless for gameplay. Dot product returns 54, a number that doesn't answer the question at all. This is why KNN, clustering, and spatial queries use Euclidean distance.

#### 3.1.3 Scenario Reset

- After a calculation completes, the user can select a new scenario and click "Run Analysis" again
- Previous results are cleared; new animation begins

### 3.2 Three-Panel Visualization

#### 3.2.1 Layout

Three equal-width columns, each dedicated to one metric:

- **Left:** Euclidean Distance (Blue `#0f62fe`)
- **Center:** Cosine Similarity (Purple `#6929c4`)
- **Right:** Dot Product (Green `#198038`)

Each panel contains:

1. **Header** with metric name and colored top border
2. **SVG visualization** (400x400 viewport) showing the 2D vector plot with metric-specific overlay
3. **Formula display** with current values substituted (monospace font)
4. **Result value** (large numeric display)
5. **Verdict badge** -- green "Best for this scenario" or gray "Misleading here" with brief explanation

#### 3.2.2 Euclidean Distance Panel - "The Ruler"

- **Visualization:** Two vectors drawn from origin. A dashed line connects the tips of Vector A and Vector B.
- **Animation:** The dashed line "grows" from the tip of Vector A toward Vector B (measuring tape effect) using SVG `stroke-dashoffset` animation over ~1 second.
- **Formula overlay:** `d = sqrt((a1-b1)^2 + (a2-b2)^2)` with values filled in.
- **Student takeaway:** "This is the 'as the crow flies' distance. It cares about exactly where the points are."

#### 3.2.3 Cosine Similarity Panel - "The Protractor"

- **Visualization:** Two vectors drawn from origin as arrows. An arc drawn at the origin between the two vectors.
- **Animation:** The arc "sweeps" from Vector A's angle toward Vector B's angle over ~1 second. The angle value in degrees appears at the arc.
- **Formula overlay:** `cos(theta) = (A . B) / (|A| * |B|)` with values filled in.
- **Student takeaway:** "This only cares about the direction. Length doesn't matter here."

#### 3.2.4 Dot Product Panel - "The Shadow"

- **Visualization:** Two vectors from origin. A perpendicular line drops from the tip of Vector A onto Vector B. The "shadow" (scalar projection) is highlighted on Vector B.
- **Animation:** The perpendicular line drops down and the shadow segment extends along Vector B over ~1 second.
- **Formula overlay:** `A . B = a1*b1 + a2*b2` with values filled in.
- **Student takeaway:** "This measures how much one vector 'pushes' in the direction of the other. It's affected by both angle and length."

### 3.3 Calculation Engine

#### 3.3.1 Step-by-Step Execution

Calculations run sequentially through all three metrics with animated timing:

1. **Setup phase:** Load scenario, draw vectors (no metric overlays yet)
2. **Euclidean phase:** Show substeps in activity log, animate SVG overlay
3. **Cosine phase:** Same pattern
4. **Dot Product phase:** Same pattern
5. **Verdict phase:** Show comparison, highlight winner, display insight

#### 3.3.2 Event Types

The calculation engine is a Python generator yielding typed event dictionaries:

- `phase_start` -- announces a new phase
- `scenario_loaded` -- signals scenario data is ready for rendering
- `calc_step` -- a single computation substep (for activity log)
- `viz_frame` -- an SVG string for animation frame
- `metric_result` -- the final scalar result
- `insight` -- an educational observation
- `comparison` -- cross-metric comparison
- `winner` -- the recommended metric with explanation
- `complete` -- all computation finished

#### 3.3.3 Timing

- Between calculation steps: 300ms pause
- Between animation frames: 50ms pause (~20 fps)
- Phase transitions: 500ms pause
- Insight display: 800ms pause

### 3.4 Activity Log (Sidebar)

- Scrollable container (400px max height) in the sidebar
- Timestamped entries (`HH:MM:SS` format)
- Color-coded by metric (blue for Euclidean, purple for Cosine, green for Dot Product)
- Shows each computation substep as it executes
- Shows insight messages in a distinct style
- Adapted directly from the Decision Chamber's ActivityLog pattern

### 3.5 Insight Box

- Positioned below the three panels in the main content area
- Displays the key educational takeaway for the current scenario
- Updated progressively as the calculation runs
- Highlights the "aha moment" -- why one metric is correct and others are misleading

---

## 4. Non-Functional Requirements

### 4.1 Performance

- App should load in under 3 seconds locally
- Animations should be smooth at ~20 fps (50ms frame interval)
- No external API calls or network dependencies during operation

### 4.2 Dependencies

- **Minimal footprint:** Only `streamlit>=1.41.0` as an external dependency
- **No numpy, matplotlib, or plotly** -- math uses Python stdlib `math` module
- Pure SVG generation in Python (no JavaScript charting libraries)

### 4.3 Compatibility

- Python >= 3.12
- Package manager: uv
- Runs locally via `uv run streamlit run app.py`
- Tested on Windows (primary development environment)

### 4.4 Design System

- IBM Carbon Design styling (via `/carbon-streamlit` skill)
- Font: IBM Plex Sans (body), IBM Plex Mono (formulas, code)
- Carbon color palette for UI chrome
- Metric-specific accent colors for panels and log entries

---

## 5. Technical Architecture

### 5.1 Project Structure

```
Vector_Distance_Metrics/
├── .streamlit/
│   └── config.toml                    # Streamlit theme config
├── app.py                             # Thin launcher script
├── pyproject.toml                     # uv project config
├── docs/
│   └── PRD.md                         # This document
└── src/
    └── similarity-showdown/
        ├── __init__.py
        ├── app.py                     # Streamlit entry point, event loop
        ├── config.py                  # Constants, colors, timing, metadata
        ├── scenarios.py               # Scenario dataclass + predefined data
        ├── calculator.py              # Generator-based calculation engine
        ├── metrics/
        │   ├── __init__.py
        │   ├── base.py                # Abstract BaseMetric class
        │   ├── euclidean.py           # Euclidean distance implementation
        │   ├── cosine.py              # Cosine similarity implementation
        │   └── dot_product.py         # Dot product implementation
        └── ui/
            ├── __init__.py
            ├── styles.py              # IBM Carbon CSS
            ├── metric_panels.py       # Three-column MetricPanel class
            ├── vector_viz.py          # SVG generation for visualizations
            ├── activity_log.py        # Timestamped calculation log
            └── scenario_selector.py   # Sidebar scenario picker
```

### 5.2 Key Design Decisions

| Decision      | Choice                                   | Rationale                                                                        |
| ------------- | ---------------------------------------- | -------------------------------------------------------------------------------- |
| Visualization | Custom SVG via `st.components.v1.html()` | Full animation control, proven in Decision Chamber, no extra dependencies        |
| Math library  | Python stdlib `math`                     | 2D vectors with 2 components -- trivial math, no need for numpy                  |
| Animation     | Frame-by-frame SVG swap in `st.empty()`  | Simple, reliable in Streamlit, avoids complex JS state management                |
| Architecture  | Python generator yielding events         | Matches Decision Chamber pattern, decouples computation from UI                  |
| Interactivity | Deferred to post-MVP                     | Core scenario mode must work first; drag interaction adds significant complexity |

### 5.3 SVG Coordinate System

- SVG viewport: 400x400 pixels
- Mathematical origin mapped to center of viewport (200, 200)
- Y-axis inverted (SVG y increases downward, math y increases upward)
- Utility function `world_to_svg(x, y)` handles the transformation
- Grid lines at regular intervals, axis labels at edges

---

## 6. UI/UX Specification

### 6.1 Page Layout

```
+===================================================================+
| SIDEBAR                  |  MAIN CONTENT                           |
|                          |                                          |
| THE DISTANCE LAB         |  THE DISTANCE LAB                       |
| [logo area]              |  "See how three metrics interpret        |
|                          |   the same vectors differently"          |
| ---- Scenario ----       |                                          |
| [Dropdown selector]      |  [Phase Badge: "Cosine Similarity"]      |
| [Scenario description]   |                                          |
| [Domain: NLP]            |  +--Euclidean--+ +---Cosine--+ +--Dot--+ |
|                          |  |  [SVG viz]  | | [SVG viz] | |[SVG] | |
| [Run Analysis] button    |  |             | |           | |      | |
|                          |  | d = 6.71    | | cos = 1.0 | | 15.0 | |
| ---- Calculation Log --- |  | "Misleading"| | "Winner!" | | "OK" | |
| [10:30:01] [EUCLIDEAN]   |  +-------------+ +-----------+ +------+ |
|   Computing (a1-b1)^2    |                                          |
| [10:30:01] [COSINE]      |  +-- Insight Box ----------------------+ |
|   Computing A.B = ...    |  | "Cosine returns 1.0 because both    | |
| [10:30:02] [INSIGHT]     |  |  vectors point the same direction,  | |
|   Notice how Cosine...   |  |  regardless of their length!"       | |
|                          |  +------------------------------------+ |
| [scrollable, 400px]      |                                          |
+===================================================================+
```

### 6.2 Color Scheme

- **Page background:** White `#ffffff`
- **Sidebar:** Light gray `#f4f4f4`
- **Text:** Dark `#161616` (primary), `#525252` (secondary)
- **Euclidean panel accent:** Blue `#0f62fe`
- **Cosine panel accent:** Purple `#6929c4`
- **Dot Product panel accent:** Green `#198038`
- **Winner badge:** Green `#24a148` background
- **Misleading badge:** Gray `#e0e0e0` background

### 6.3 Interaction Flow

1. User opens the app -- sees sidebar with scenario dropdown, main area with placeholder panels
2. User selects a scenario from the dropdown -- description and data preview appear
3. User clicks "Run Analysis" -- calculation begins:
   - Phase badge updates as each metric is calculated
   - Activity log fills with timestamped computation steps
   - SVG animations play in sequence (Euclidean, then Cosine, then Dot Product)
   - Each panel shows its result and verdict badge when its calculation completes
4. Verdict phase -- insight box appears with the educational takeaway
5. User can select a new scenario and click "Run Analysis" again to reset

---

## 7. Future Enhancements (Post-MVP)

### 7.1 Interactive Drag Mode

- Toggle in sidebar: "Interactive Mode"
- Shared SVG canvas where students drag vector endpoints
- All three metrics recalculate and update in real-time
- Implemented via Streamlit Components v2 for bidirectional JS-Python communication
- Number input controls as fallback/alternative to drag

### 7.2 Additional Scenarios

- **Orthogonal Vectors:** A = [3, 0], B = [0, 4] -- cosine = 0, dot product = 0, Euclidean = 5
- **High-Dimensional Conceptual:** Show that these principles extend to 768+ dimensions in real embeddings
- **Custom Scenario Builder:** Let students define their own vectors and labels

### 7.3 3D Visualization

- Optional toggle to show 3-component vectors in a 3D view
- Would require a lightweight 3D renderer (three.js component)

### 7.4 Quiz Mode

- After viewing a scenario, ask the student "Which metric would you choose?" before revealing the answer
- Track correct/incorrect answers for self-assessment

---

## 8. Build Phases

### Phase 1: Foundation

- Project structure, config, scenario dataclass and data
- Root launcher script, pyproject.toml

### Phase 2: Computation Engine

- BaseMetric abstract class
- Three metric implementations (compute, compute_steps, generate_viz_frames)
- Calculator generator engine

### Phase 3: Static UI

- Run `/carbon-streamlit` for styling scaffold
- Activity log, scenario selector, metric panels
- Main app.py wiring -- static results, no animation

### Phase 4: Animated Visualizations

- SVG generation functions for all three metrics
- Animation frame yielding in calculator
- Event loop with timing in app.py

### Phase 5: Polish

- Edge case handling (zero vectors, identical vectors)
- README documentation
- Additional scenarios

### Phase 6: Interactive Mode (Post-MVP)

- Streamlit Components v2 drag component
- Real-time metric updates on drag
- Mode toggle in sidebar

---

## 9. Success Criteria

1. A student can select any of the 4 predefined scenarios and watch all three metrics animate their calculations side by side
2. The "winner" for each scenario is clearly indicated with an explanation of why
3. The activity log shows comprehensible, step-by-step computation
4. The app runs locally with `uv run streamlit run app.py` with no external API keys required
5. The visual design is consistent with IBM Carbon Design and the Decision Chamber's aesthetic
6. A student who completes all 4 scenarios can articulate when to use Euclidean vs. Cosine vs. Dot Product
