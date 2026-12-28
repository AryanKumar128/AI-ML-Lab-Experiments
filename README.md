# Artificial Intelligence and Machine Learning Practicals

**Name:** Aryan Kumar  
**Programme:** B.Tech – Computer Science and Engineering (AI & ML)  
**University:** Rungta International Skills University

This repository contains practical programs for all five units of the Artificial Intelligence and Machine Learning practical syllabus.

## Programming languages used

| Units | Language | Details |
|---|---|---|
| Unit 1 and Unit 2 | Prolog | Practical programs 01–12 |
| Unit 3, Unit 4 and Unit 5 | Python 3 | Practical programs 13–30 |

**Important:** Unit 1 and Unit 2 are implemented in Prolog. Unit 3, Unit 4 and Unit 5 are implemented in Python.

## Repository structure

```text
Aryan_Kumar_AI_ML_Practicals/
├── Unit_1_Introduction_to_AI/                 # Prolog
├── Unit_2_Problem_Solving_and_Searching/      # Prolog
├── Unit_3_Knowledge_Representation_and_Reasoning/ # Python
├── Unit_4_Reasoning_Under_Uncertainty_and_Game_Playing/ # Python
├── Unit_5_Machine_Learning_and_AIML/          # Python
└── README.md
```

## Unit-wise practicals

### Unit 1 – Introduction to AI (Prolog)

1. Knowledge base using facts, predicates, clauses and goals.
2. Arithmetic operations, factorial and Fibonacci using recursion.
3. List operations: append, reverse, member and length.
4. Timetable database and queries.
5. Student performance classification using rules.
6. Breadth-First Search (BFS) for shortest path in a graph.

### Unit 2 – Problem Solving and Searching (Prolog)

7. Greedy Best-First Search.
8. A* Search algorithm.
9. Hill Climbing.
10. Simulated Annealing.
11. Map Coloring using Constraint Satisfaction and backtracking.
12. N-Queens using backtracking.

### Unit 3 – Knowledge Representation and Reasoning (Python)

13. Blocks World problem.
14. Course advisory system.
15. Resolution and unification.
16. Semantic network and forward chaining.
17. Legal eligibility checker.
18. Fault diagnosis expert system.

### Unit 4 – Reasoning Under Uncertainty and Game Playing (Python)

19. Bayes' theorem for diagnostic reasoning.
20. Bayesian Network.
21. Confidence factors and probability weights.
22. Weather prediction using probabilistic reasoning.
23. Tic-Tac-Toe using Minimax.
24. Alpha-Beta Pruning.

### Unit 5 – Machine Learning and AIML (Python)

25. Naive Bayes classification.
26. Data normalization using Min-Max scaling and Standardization.
27. Student performance prediction.
28. Bias-Variance tradeoff.
29. Confusion matrix and classification accuracy.
30. Loan approval classification with Precision, Recall and F1-score.

## Software requirements

- **For Unit 1 and Unit 2:** SWI-Prolog.
- **For Unit 3, Unit 4 and Unit 5:** Python 3.9 or later.
- Any code editor, such as Visual Studio Code, is suitable.

### Python libraries

Some Unit 5 programs use NumPy, Pandas and Scikit-learn. Install them from the terminal:

```bash
python -m pip install numpy pandas scikit-learn
```

## How to run the practicals

### Run a Prolog practical (Unit 1 or Unit 2)

1. Install SWI-Prolog.
2. Open SWI-Prolog.
3. Load the required `.pl` file. Example:

```prolog
?- ['Unit_1_Introduction_to_AI/Practical-01-Knowledge-Base.pl'].
```

4. Run the predicate/query defined in that practical file.

### Run a Python practical (Unit 3, Unit 4 or Unit 5)

1. Install Python 3.
2. Open this repository folder in VS Code or a terminal.
3. Run the required file. Example:

```bash
python Unit_3_Knowledge_Representation_and_Reasoning/practical_13_blocks_world.py
```

For Windows, this command can also be used:

```powershell
py Unit_3_Knowledge_Representation_and_Reasoning/practical_13_blocks_world.py
```

Replace the example path with the practical file you want to execute. Install the libraries listed above before running Unit 5 programs that require them.

## Learning objectives

- Understand basic AI concepts and knowledge representation.
- Implement logical reasoning and search techniques.
- Solve problems using recursion, graph search and backtracking.
- Apply probabilistic reasoning to uncertain situations.
- Understand game-playing algorithms such as Minimax and Alpha-Beta Pruning.
- Apply basic machine learning classification techniques.
- Perform data preprocessing and evaluate classification models.

## Author

**Aryan Kumar**  
B.Tech – Computer Science and Engineering (AI & ML)  
Rungta International Skills University
