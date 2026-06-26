# Interactive Treemap Visualization System

An interactive Python application for visualizing hierarchical datasets using treemap layouts. The system represents hierarchical structures as recursively partitioned rectangles, allowing users to explore large datasets through an intuitive graphical interface.

The visualization engine is designed around a reusable tree abstraction, enabling multiple hierarchical data sources—including local file systems and research publication datasets—to be rendered through the same rendering pipeline.

---

## Features

- Interactive treemap visualization using Pygame
- Recursive proportional rectangle layout algorithm
- Hierarchical tree abstraction supporting multiple data sources
- Dynamic expansion and collapse of tree structures
- Interactive node selection, movement, resizing, and deletion
- File system visualization based on directory and file sizes
- Research publication visualization grouped by category and year
- Object-oriented architecture emphasizing extensibility and code reuse

---

## Project Architecture

```
                   TMTree
                      │
        ┌─────────────┴─────────────┐
        │                           │
 FileSystemTree                PaperTree
        │                           │
        └─────────────┬─────────────┘
                      │
              Treemap Visualizer
                 (Pygame GUI)
```

The visualization engine operates independently of the underlying dataset. Any hierarchical data structure that inherits from the `TMTree` abstraction can be rendered without modifying the visualization logic.

---

## Technical Highlights

### Recursive Tree Traversal

The application models hierarchical datasets as recursive tree structures, supporting efficient traversal, manipulation, and rendering of nested nodes.

### Treemap Layout Algorithm

Rectangle dimensions are computed proportionally according to each node's relative size, recursively partitioning the available display area while preserving spatial relationships.

### Object-Oriented Design

The system employs inheritance, abstraction, and polymorphism to separate visualization logic from data representation, allowing multiple dataset types to share a common rendering engine.

### Event-Driven User Interaction

An event-driven Pygame interface enables users to:

- Navigate hierarchical structures
- Expand and collapse nodes
- Move leaf nodes between parent nodes
- Dynamically resize data elements
- Delete nodes from the visualization
- Focus on subtrees for detailed exploration

---

## Repository Structure

```
.
├── tm_trees.py                # Core tree abstraction and treemap layout algorithm
├── papers.py                  # Research publication dataset parser
├── treemap_visualiser.py      # Interactive Pygame visualization engine
├── research_papers.csv        # Sample publication dataset
├── sample_filesystem/         # Demonstration file system hierarchy
├── test_project_smoke.py      # Smoke tests
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository and install the required dependencies.

```bash
python3 -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate

pip install pygame pytest
```

---

## Running the Application

Launch the interactive visualizer:

```bash
python treemap_visualiser.py
```

By default, the application visualizes the included research publication dataset.

To instead visualize a local directory, edit the demo configuration near the bottom of `treemap_visualiser.py` and switch to the file-system demo.

---

## Controls

| Action | Control |
|---------|---------|
| Select / Deselect Node | Left Mouse Click |
| Expand Node | **E** |
| Expand Entire Subtree | **A** |
| Collapse Parent | **C** |
| Collapse Entire Tree | **X** |
| Focus on Selected Node | **Q** |
| Return to Parent View | **B** |
| Increase Leaf Size | **↑** |
| Decrease Leaf Size | **↓** |
| Move Selected Leaf | **M** (hover over destination folder) |
| Delete Selected Node | **Delete** (Backspace on macOS) |

---

## Testing

Run the smoke tests with:

```bash
pytest -q
```

The tests verify:

- Tree construction
- Rectangle layout correctness
- Node movement
- Node deletion
- Size propagation and invariants

---

## Technologies

- Python
- Pygame
- Object-Oriented Programming
- Recursive Algorithms
- Tree Data Structures
- Event-Driven Programming
- CSV Parsing

---

## Future Improvements

Potential enhancements include:

- Additional hierarchical dataset adapters
- Search and filtering capabilities
- Improved treemap layout heuristics
- Color mapping based on metadata
- Export visualizations as PNG or SVG
- Interactive statistics and tooltips