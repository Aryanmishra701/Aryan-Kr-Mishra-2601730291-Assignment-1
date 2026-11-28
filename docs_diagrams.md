# Capstone diagrams (Mermaid source)

## Entity relationship overview
```mermaid
erDiagram
  ADMIN {
    int id PK
    string username
    string password_hash
  }
  PROJECT {
    int id PK
    string title
    string category
    text description
    string tech_stack
    boolean featured
  }
  SKILL {
    int id PK
    string name
    string category
    int proficiency
  }
  MESSAGE {
    int id PK
    string name
    string email
    string subject
    text body
    datetime created_at
    boolean is_read
  }
```

## High-level use cases
```mermaid
flowchart TD
  Visitor([Visitor]) --> Browse[Browse portfolio]
  Visitor --> Enquiry[Submit contact enquiry]
  Visitor --> Ask[Ask FAQ assistant]
  Admin([Administrator]) --> Login[Authenticate]
  Login --> Manage[Manage projects and skills]
  Login --> Inbox[Review contact messages]
```

## Request flow
```mermaid
flowchart LR
  UI[Browser UI] --> Flask[Flask application]
  Flask --> ORM[SQLAlchemy]
  ORM --> DB[(SQLite database)]
  Flask --> NLP[TF-IDF FAQ retrieval]
  NLP --> Response[Curated FAQ answer]
```
