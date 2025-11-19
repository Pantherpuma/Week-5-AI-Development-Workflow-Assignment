AI Development Workflow – Assignment Submission

Course: AI for Software Engineering
Student: Panther Gabriel Deng
Submission Format: PDF + GitHub Repository

📘 Overview

This repository contains my complete submission for the AI Development Workflow assignment.
The project demonstrates a practical understanding of how AI systems are developed — from problem formulation and data handling to modelling, deployment, and ethical evaluation.

The assignment is divided into four major sections:

Short Answer Questions

Case Study Application

Critical Thinking and Ethical Considerations

Reflection & Workflow Diagram

The final PDF document is included under the docs/ folder.

📂 Repository Structure
AI-Development-Workflow-Assignment/
│
├── README.md
│
├── docs/
│   ├── AI_Workflow_Assignment.pdf
│   ├── workflow_diagram.png
│   └── architecture_notes.md
│
├── src/
│   ├── data_preprocessing.py
│   ├── model_training.py
│   ├── evaluation.py
│   ├── deployment_api.py
│   └── utils.py
│
├── notebooks/
│   └── exploratory_data_analysis.ipynb
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── samples/
│
└── requirements.txt

🧠 Assignment Summary
Part 1 – Short Answer Questions

Covers fundamental concepts in the AI workflow:

Defining an AI problem (student dropout prediction)

Data sourcing and preprocessing

Model development using Random Forest

Evaluation using precision/recall and discussion of concept drift

Part 2 – Case Study: Hospital Readmission Prediction

A real-world healthcare use case involving:

Problem scoping

EHR data sources and privacy considerations

Preprocessing pipeline with feature engineering

Model selection (XGBoost), confusion matrix, precision & recall

Deployment strategy with API integration and regulation compliance

Optimization methods to avoid overfitting

Part 3 – Critical Thinking

Addresses ethics and trade-offs:

Impact of bias on patient safety

Strategies for fairness

Interpretability vs accuracy in healthcare settings

Hardware/resource constraints and model choice

Part 4 – Reflection & Workflow Diagram

Includes:

Personal reflection on the workflow

A complete flowchart illustrating all AI development stages

🔧 How to Use the Code
Install Dependencies
pip install -r requirements.txt

Run Preprocessing
python src/data_preprocessing.py

Train Model
python src/model_training.py

Evaluate Model
python src/evaluation.py

Run the Deployment API
uvicorn src.deployment_api:app --reload

📑 Documents Included

AI_Workflow_Assignment.pdf – main report

workflow_diagram.png – AI workflow visual

Extra notes and code references

📬 Contact

For questions or corrections, feel free to reach out on the PLP Academy Community.
