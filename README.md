# Flowchartlang
CISC121 final project
# video
https://drive.google.com/file/d/1cnDGL2qdpb61EkBtKQKF1lkK04L1nTCk/view?usp=drive_link

# Overview
Flowchartlang is a visual programming language built in python. it allows users to create and exectute flowcharts like code, similar to Scratch. It's useful to help understand programming logic, algorithms, loops, conditionals, without having to write code.

# Features
- a flowchart editor with 6 node types, Start, End, Input, Output, Decision, Assignmnet
- Arithmetic, boolean, and conditional branches
- automatic step by step execution
- manually stepping forwards and backwards
- highlights current node
- show variables, outputs, errors as they change
- infinite loop detection 
# installation
using Python 3.15.x (likely works with older versions like Python 3.12.x, but i haven't tested)
install the dependencies
```bash
pip install -r requirements.txt
```
Launch the app 
```bash
python app.py
```
Open ``http://127.0.0.1:8050`` in a browser

# Lessons learned
Learned how to navigate and modify graphs in python, learned the simple ins and outs of an interpreted language, GUI experience with dash, (With the help of templates from the cytoscape docs), how to use ASTs in python, a simple high-level understand of ASTs, and how to safely evaluate python expressions without using eval.
# Opportunities
if i was to work more on this i would make the GUI look nicer, allow users to use more expressions such as powers, modulus, and floor div. making the web application work with multiple users (as of now if multiple users open it, it's very glitchy and users share unsynced flowcharts), improve infinite loop detection, such as variable going away from the loop condition
# Wins 
- the ast operations work very well, expressions can be validated well. 
- GUI is functional and the entire language operates smoothly 
- very intuitive
