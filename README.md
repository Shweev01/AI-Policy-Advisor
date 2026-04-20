# PolicyAI – Government Scheme Recommendation Platform

## Overview

* PolicyAI is an AI-powered platform designed to improve citizen awareness and accessibility to government welfare schemes in India.
* The system analyzes user-provided details and recommends relevant policies using both rule-based logic and an agentic AI approach.
* It aims to reduce misinformation, simplify eligibility discovery, and provide direct access to official scheme resources.

---

## Problem Statement

* Many citizens are unaware of government schemes they are eligible for.
* Existing information sources are fragmented, complex, or difficult to navigate.
* Lack of personalization leads to low adoption of welfare programs.

---

## Objectives

* Provide personalized scheme recommendations based on user profile.
* Ensure access to authentic and official government links.
* Build a scalable platform using modern AI and backend technologies.
* Demonstrate integration of rule-based systems with agentic AI.

---

## Features

* User profile-based scheme recommendation
* Agentic AI-powered analysis using LLM and tools
* Rule-based recommendation engine
* Scheme exploration with search functionality
* Detailed scheme view with eligibility and benefits
* Official links for direct access to government portals
* Scheme statistics dashboard
* State-based filtering capability
* Enhanced UI with a dedicated frontend portal

---

## System Architecture

* Frontend: Streamlit application and enhanced HTML UI
* Backend: FastAPI
* AI Layer: LangChain-based agentic system integrated with LLM provider
* Data Layer: CSV dataset containing government schemes

---

## API Endpoints

* `GET /schemes`

  * Returns list of all available schemes

* `POST /recommend`

  * Provides rule-based scheme recommendations

* `POST /ai-recommend`

  * Provides AI-powered recommendations using agentic reasoning

---

## Project Structure

* backend/

  * main.py
  * agent.py
  * tools.py
  * scheme_engine.py

* frontend/

  * gov_scheme_portal.html  (enhanced UI interface)

* app.py

  * Streamlit frontend application

* central_gov_schemes_india.csv

  * Dataset of schemes

* README.md

---

## Installation and Setup

### Prerequisites

* Python 3.9 or above
* pip package manager

### Steps

* Clone the repository

* Install dependencies

  * `pip install -r requirements.txt`

* Run backend server

  * `uvicorn backend.main:app --reload`

* Run Streamlit frontend (optional)

  * `streamlit run app.py`

* Run enhanced UI

  * Open `frontend/gov_scheme_portal.html` in a browser after starting the backend

---

## Usage

* Start the FastAPI backend server
* Open the HTML frontend or Streamlit app
* Enter user details such as age, income, category, and state
* View recommended schemes
* Click on a scheme to view detailed information
* Access official government links for application

---

## Technologies Used

* Python
* FastAPI
* Streamlit
* HTML, CSS, JavaScript
* LangChain
* LLM Provider (e.g., Groq or Gemini)
* Pandas

---

## Future Enhancements

* Integration with real government APIs
* User authentication and profile management
* Persistent user history
* Advanced eligibility scoring mechanism
* Multilingual support
* Deployment on cloud platforms

---

## Conclusion

* PolicyAI demonstrates the practical application of AI in public service delivery.
* It combines data engineering, backend development, and agentic AI to solve a real-world problem.
* The platform can be extended into a full-scale civic technology solution.

---
