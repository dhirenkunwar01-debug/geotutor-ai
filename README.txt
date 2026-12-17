GEOTUTOR AI
============================================================

Project:
An Ontology-Based Intelligent Tutoring System for Geometric
Area Calculation Using Adaptive Learning and Personalised
Feedback.

Module: COM7032M - Artificial Intelligence
University: York St John University

1. SYSTEM REQUIREMENTS
------------------------------------------------------------
Python 3.14 (tested environment)
Owlready2 0.51
Tkinter
Protege 5.6.9 (for ontology inspection and reasoning)

2. INSTALLATION
------------------------------------------------------------
Open a terminal inside the project folder.

Install the required Python dependency:

python -m pip install -r requirements.txt

3. RUNNING THE APPLICATION
------------------------------------------------------------
Launch the graphical tutoring application:

python gui.py

The terminal-based tutoring application can be launched using:

python tutor.py

4. MAIN FEATURES
------------------------------------------------------------
- Ontology-based knowledge representation
- 24 geometric area questions
- Four geometric shapes
- Three difficulty levels
- Rule-based adaptive learning
- Personalised feedback and hints
- Learner performance tracking
- Graphical user interface
- Session restart functionality

5. TESTING
------------------------------------------------------------
Run the following commands:

python test_ontology.py
python test_adaptive.py
python test_feedback.py

The final ontology validation confirmed:
- 24 questions
- 8 Easy questions
- 8 Medium questions
- 8 Hard questions
- Zero mathematical validation errors

6. PROJECT FILES
------------------------------------------------------------
geometry.owl       - Final OWL ontology
gui.py             - Graphical tutoring application
adaptive.py        - Adaptive learning algorithm
feedback.py        - Standalone feedback module
tutor.py           - Terminal-based tutor
main.py            - Initial implementation
expand_ontology.py - Development utility
test_ontology.py   - Ontology and mathematical validation
test_adaptive.py   - Adaptive learning testing
test_feedback.py   - Standalone feedback testing
requirements.txt   - Python dependencies
README.txt         - Installation and execution instructions

7. IMPORTANT NOTES
------------------------------------------------------------
Keep geometry.owl in the same directory as the Python files.

Protege is not required to remain open when running the
Python application.

Do not run expand_ontology.py during normal application use.
It is retained as development evidence.

The prototype demonstrates technical functionality.
Educational effectiveness has not been established through
formal learner studies.

============================================================
END OF DOCUMENT
============================================================