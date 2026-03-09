# AI-Resume-Screening-System
AI-powered resume screening system that analyzes resumes and job descriptions using semantic similarity with BERT embeddings. The application extracts resume text, detects candidate skills, identifies missing skills, and calculates a resume–job match score through an interactive Streamlit interface.

## Project Overview

The AI Resume Screening System is a Machine Learning application that evaluates how well a candidate's resume matches a job description. The system uses semantic similarity techniques from Natural Language Processing to compare resume content with job requirements and generate a match score.
Instead of simple keyword matching, the system uses transformer-based embeddings from BERT to understand the contextual meaning of text.
The application also detects candidate skills from the resume and identifies missing skills relative to the job description.

## Features

- Resume upload and automatic text extraction from PDF files
- Resume–job description semantic similarity scoring
- Candidate skill detection from resume content
- Identification of missing skills required for the job
- Interactive web interface for real-time analysis

## Technologies Used

- Programming Language
- Python
- Libraries
- sentence-transformers
- scikit-learn
- pdfplumber
- NumPy
- Pandas
- Web Application
- Streamlit
