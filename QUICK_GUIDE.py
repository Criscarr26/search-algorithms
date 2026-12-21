#!/usr/bin/env python3
"""
QUICK START GUIDE

This file explains how to run the Uninformed Search Algorithms project.
"""

import os
import sys

def mostrar_guia():
    """Show the usage guide."""
    
    guia = """
╔════════════════════════════════════════════════════════════════════╗
║          UNINFORMED SEARCH ALGORITHMS - QUICK START GUIDE          ║
╚════════════════════════════════════════════════════════════════════╝

📋 MAIN FILES:
   • main.py          → Main interactive program (RECOMMENDED)
   • test_all.py      → Automatic tests of every case
   • verify.py        → Quick check that everything works

🚀 HOW TO RUN:

   OPTION 1 - Interactive program (recommended):
   ────────────────────────────────────────────────
   python main.py
   
   This opens a menu where you can choose:
   • Simple Graph (quick tests)
   • City Route
   • Cost Map
   • Maze
   
   The program shows the results of every algorithm
   on the chosen problem.

   OPTION 2 - Run all the tests:
   ──────────────────────────────────────
   python test_all.py
   
   Runs all 4 test cases with all 5 algorithms
   automatically.

   OPTION 3 - Quick check:
   ───────────────────────────────
   python verify.py
   
   Checks that every module is installed correctly
   and runs a simple BFS test.

📁 PROJECT STRUCTURE:
   ────────────────────────
   search-algorithms/
   ├── algorithms/           (MODULE: algorithm implementations)
   │   ├── bfs.py           → BFS (Breadth-First Search)
   │   ├── dfs.py           → DFS (Depth-First Search)
   │   ├── dls.py           → DLS (Depth-Limited Search)
   │   ├── ids.py           → IDS (Iterative Deepening)
   │   └── ucs.py           → UCS (Uniform Cost)
   │
   ├── problems/             (MODULE: test cases)
   │   ├── graph.py         → Grafo class
   │   └── test_cases.py    → Predefined test cases
   │
   ├── main.py              → Main program
   ├── test_all.py          → Test script
   ├── verify.py            → Quick check
   ├── visualization.py     → Visualization module
   ├── README.md            → Full documentation
   └── requirements.txt     → Dependencies

🎯 TEST CASES:

   1️⃣  SIMPLE GRAPH (6 nodes)
       Simple structure for a quick check
       Time: < 1ms

   2️⃣  CITY ROUTE (5 cities)
       Route finder between Spanish city names (illustrative distances)
       Time: < 1ms

   3️⃣  COST MAP (9 nodes)
       Tree with varying weights to compare optimality
       Time: < 1ms

   4️⃣  MAZE (3×4)
       Route search in a maze stored as a grid
       Time: < 1ms

📊 THE 5 ALGORITHMS:

   BFS (Breadth-First Search)
   ├─ Structure: Queue (FIFO)
   ├─ Optimal: ✓ Yes (in number of steps)
   ├─ Complete: ✓ Yes
   └─ Memory: High

   DFS (Depth-First Search)
   ├─ Structure: Stack (LIFO)
   ├─ Optimal: ✗ No
   ├─ Complete: ✓ Yes (in finite graphs)
   └─ Memory: Low

   DLS (Depth-Limited)
   ├─ Structure: Stack with a limit
   ├─ Optimal: ✗ No
   ├─ Complete: Partly (if the solution is within the limit)
   └─ Memory: Low

   IDS (Iterative Deepening)
   ├─ Structure: Repeated DLS
   ├─ Optimal: ✓ Yes
   ├─ Complete: ✓ Yes
   └─ Memory: Medium

   UCS (Uniform Cost)
   ├─ Structure: Priority queue
   ├─ Optimal: ✓ Yes (in total cost)
   ├─ Complete: ✓ Yes
   └─ Memory: High

✨ OUTPUT:

   For each search it shows:
   • The path found (or that there is none)
   • The list of explored nodes
   • The total number of explored nodes
   • The total cost (for UCS)
   • The run time in milliseconds
   • A comparison table of every algorithm

💡 USAGE EXAMPLES:

   Example 1: Find the shortest route
   ───────────────────────────────────
   python main.py
   [Choose option 2: City Route]
   → You will see how BFS and IDS find the best route
   → UCS also takes distances into account

   Example 2: Solve the maze quickly
   ──────────────────────────────────────────
   python test_all.py
   [It reaches the maze case automatically]
   → Every algorithm solves the maze
   → You will see which one is more efficient

   Example 3: Quick test
   ───────────────────────
   python verify.py
   → Checks that everything is installed correctly
   → Shows a simple example of BFS in action

🔧 REQUIREMENTS:

   • Python 3.8 or later
   • NO external dependencies
   • Only standard libraries: collections, heapq, typing, time

💻 QUICK COMMAND:

   cd search-algorithms && python main.py

📚 DOCUMENTATION:

   Every module is documented:
   • README.md → Full documentation
   • Every .py file has docstrings
   • Every function documents its Args, Returns and Raises

❓ FREQUENTLY ASKED QUESTIONS:

   Q: Why does IDS explore more nodes than BFS?
   A: IDS repeats searches with increasing limits, so it explores
      nodes several times across the earlier iterations.

   Q: Which algorithm should I use?
   A: 
   • For small graphs: BFS
   • For great depth: DFS
   • For optimality with costs: UCS
   • For very large spaces: IDS

   Q: Can I add my own graphs?
   A: Yes, edit test_cases.py or write a new function
      that returns (Grafo, inicio, objetivo)

✅ INSTALLATION CHECK:

   python verify.py
   
   This tells you whether everything works.

═════════════════════════════════════════════════════════════════════
Ready to explore search algorithms! 🎯
═════════════════════════════════════════════════════════════════════
"""
    
    print(guia)


if __name__ == "__main__":
    mostrar_guia()
