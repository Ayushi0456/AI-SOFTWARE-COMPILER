# AI Software Compiler

## Overview

AI Software Compiler is a multi-stage system that converts natural language software requirements into structured application specifications.

Instead of directly generating output from a single prompt, the system follows a compiler-like architecture that includes intent extraction, system design generation, schema generation, validation, and repair.

---

## Problem Statement

Given a natural language prompt such as:

"Build a CRM with login, dashboard, contacts and payments"

the system generates:

* UI Schema
* API Schema
* Database Schema
* Authentication Schema
* System Design Specification

---

## Architecture

User Prompt

↓

Intent Extraction

↓

System Design Layer

↓

Schema Generation

↓

Validation Engine

↓

Repair Engine

↓

Final Structured Output

---

## Components

### 1. Intent Extractor

Extracts:

* Application Type
* Features

Example:

Input:

Build CRM with login dashboard and payments

Output:

* App Type: CRM
* Features: Login, Dashboard, Payments

---

### 2. System Design Layer

Generates:

* Entities
* Roles
* User Flows

Example:

* User
* Contact
* Payment

Roles:

* Admin
* User

---

### 3. Schema Generator

Creates:

#### UI Schema

Pages:

* Login Page
* Dashboard
* Contacts Page
* Payment Page

#### API Schema

Endpoints:

* /login
* /contacts
* /payments

#### Database Schema

Tables:

* users
* contacts
* payments

#### Authentication Schema

Roles:

* Admin
* User

---

### 4. Validation Engine

Validates:

* Required Keys
* Schema Structure
* Missing Components

Detects issues before final output generation.

---

### 5. Repair Engine

Automatically repairs missing schema components.

Examples:

* Missing API section
* Missing Database section
* Missing Authentication section

---

## Evaluation Dataset

The project includes:

### Normal Test Cases

* CRM System
* Ecommerce Platform
* LMS System
* Contact Management System
* Payment Management System

### Edge Cases

* Build app
* Create software
* Empty prompt
* Random text input
* Incomplete requirements

---

## Technologies Used

* Python
* Streamlit

---

## Current Features

* Multi-stage Pipeline
* Intent Extraction
* System Design Generation
* Schema Generation
* Validation Engine
* Repair Engine
* Interactive Streamlit UI

---

## Future Improvements

* LLM Integration (Gemini/OpenAI)
* Advanced Validation Rules
* Automatic Code Generation
* Database Relationship Modeling
* Frontend Component Generation
* Deployment Support

---

## Project Goal

To demonstrate how natural language software requirements can be transformed into structured, validated and executable software specifications using a compiler-inspired AI architecture.
