# Architecture Diagram - Good Solution

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         Flask Application                        │
│                            (app.py)                              │
└────────────────────┬─────────────────────┬──────────────────────┘
                     │                     │
                     │ creates             │ creates
                     ↓                     ↓
      ┌──────────────────────┐  ┌──────────────────────┐
      │   StudentService     │  │    GradeService      │
      │                      │  │                      │
      │  - database          │  │  - database          │
      │  + get_all()         │  │  + get_all()         │
      │  + create()          │  │  + create()          │
      │  + delete()          │  │  + delete()          │
      │  + get_majors()      │  │  + get_semesters()   │
      └──────┬───────────────┘  └──────┬───────────────┘
             │ uses                    │ uses
             │                         │
             ↓                         ↓
      ┌──────────────┐          ┌──────────────┐
      │   Student    │          │    Grade     │
      │              │          │              │
      │  - id        │          │  - id        │
      │  - name      │          │  - student_id│
      │  - email     │          │  - course    │
      │  - age       │          │  - grade     │
      │  - major     │          │  - semester  │
      │  - gpa       │          │  - credits   │
      └──────────────┘          └──────────────┘
             ↑                         ↑
             │                         │
             └─────────┬───────────────┘
                       │ persisted by
                       ↓
              ┌────────────────┐
              │    Database    │
              │                │
              │  - db_path     │
              │  + execute()   │
              │  + fetch_all() │
              │  + initialize()│
              └────────────────┘
```

## Layer Composition

```
┌────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                         │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │  MainRoutes  │  │StudentRoutes │  │ GradeRoutes  │        │
│  │              │  │              │  │              │        │
│  │  / (home)    │  │  /students   │  │  /grades     │        │
│  │              │  │  + list      │  │  + list      │        │
│  │              │  │  + create    │  │  + create    │        │
│  │              │  │  + delete    │  │  + delete    │        │
│  └──────────────┘  └──────┬───────┘  └──────┬───────┘        │
│                           │                  │                 │
└───────────────────────────┼──────────────────┼─────────────────┘
                            │ calls            │ calls
                            ↓                  ↓
┌────────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                       │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌────────────────────────────┐  ┌────────────────────────┐   │
│  │    StudentService          │  │    GradeService        │   │
│  │                            │  │                        │   │
│  │  Responsibilities:         │  │  Responsibilities:     │   │
│  │  • Validate student data   │  │  • Validate grade data │   │
│  │  • CRUD operations         │  │  • CRUD operations     │   │
│  │  • Business rules          │  │  • Business rules      │   │
│  │  • Data aggregation        │  │  • Data aggregation    │   │
│  │                            │  │                        │   │
│  │  Composition:              │  │  Composition:          │   │
│  │  • Has Database            │  │  • Has Database        │   │
│  │  • Uses Student model      │  │  • Uses Grade model    │   │
│  └────────────┬───────────────┘  └────────┬───────────────┘   │
│               │                           │                    │
└───────────────┼───────────────────────────┼────────────────────┘
                │ uses                      │ uses
                ↓                           ↓
┌────────────────────────────────────────────────────────────────┐
│                         DATA LAYER                              │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────────┐              ┌──────────────────┐       │
│  │  Student Model   │              │   Grade Model    │       │
│  │                  │              │                  │       │
│  │  Data:           │              │  Data:           │       │
│  │  • id            │              │  • id            │       │
│  │  • name          │              │  • student_id    │       │
│  │  • email         │              │  • course        │       │
│  │  • age           │              │  • grade         │       │
│  │  • major         │              │  • semester      │       │
│  │  • gpa           │              │  • credits       │       │
│  │                  │              │                  │       │
│  │  Methods:        │              │  Methods:        │       │
│  │  • validate()    │              │  • validate()    │       │
│  │  • to_dict()     │              │  • to_dict()     │       │
│  └──────────────────┘              └──────────────────┘       │
│                                                                 │
│  ┌──────────────────────────────────────────────────┐         │
│  │              Database Manager                     │         │
│  │                                                   │         │
│  │  Responsibilities:                                │         │
│  │  • Connection management                          │         │
│  │  • Query execution                                │         │
│  │  • Transaction handling                           │         │
│  │  • Schema initialization                          │         │
│  │                                                   │         │
│  │  Composition:                                     │         │
│  │  • Has SQLite connection                          │         │
│  │  • Uses context manager pattern                   │         │
│  └──────────────────────────────────────────────────┘         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Dependency Flow

```
┌─────────────┐
│   Browser   │
└──────┬──────┘
       │ HTTP Request
       ↓
┌─────────────────────────────────────────────┐
│            Flask Application                 │
│  ┌─────────────────────────────────────┐   │
│  │         Routes Package               │   │
│  │  • Receives HTTP requests            │   │
│  │  • Calls service layer               │   │
│  │  • Returns HTTP responses            │   │
│  └──────────────┬──────────────────────┘   │
└─────────────────┼──────────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────────┐
│         Data Service Layer                   │
│  ┌─────────────────────────────────────┐   │
│  │   StudentService / GradeService      │   │
│  │  • Validates input                   │   │
│  │  • Applies business rules            │   │
│  │  • Coordinates data operations       │   │
│  │  • Returns results with messages     │   │
│  └──────────────┬──────────────────────┘   │
└─────────────────┼──────────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────────┐
│           Model Layer                        │
│  ┌─────────────────────────────────────┐   │
│  │      Student / Grade Models          │   │
│  │  • Defines data structure            │   │
│  │  • Validates data                    │   │
│  │  • Provides serialization            │   │
│  └──────────────┬──────────────────────┘   │
└─────────────────┼──────────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────────┐
│        Infrastructure Layer                  │
│  ┌─────────────────────────────────────┐   │
│  │         Database Manager             │   │
│  │  • Manages connections               │   │
│  │  • Executes SQL queries              │   │
│  │  • Handles transactions              │   │
│  └──────────────┬──────────────────────┘   │
└─────────────────┼──────────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────────┐
│           SQLite Database                    │
│              students.db                     │
└─────────────────────────────────────────────┘
```

## Component Relationships

```
                    ┌──────────────┐
                    │  Flask App   │
                    │   (app.py)   │
                    └───────┬──────┘
                            │
                 ┌──────────┼──────────┐
                 │          │          │
                 ↓          ↓          ↓
        ┌────────────┐ ┌────────┐ ┌────────────┐
        │   Config   │ │Database│ │   Routes   │
        └────────────┘ └────┬───┘ └──────┬─────┘
                            │            │
                            │ injected   │ injected
                            │ into       │ into
                            ↓            ↓
                    ┌───────────────────────┐
                    │   Data Services       │
                    │  ┌─────────────────┐  │
                    │  │ StudentService  │  │
                    │  │  - has: DB      │  │
                    │  │  - uses: Student│  │
                    │  └─────────────────┘  │
                    │  ┌─────────────────┐  │
                    │  │  GradeService   │  │
                    │  │  - has: DB      │  │
                    │  │  - uses: Grade  │  │
                    │  └─────────────────┘  │
                    └───────────────────────┘
                            │
                            │ uses
                            ↓
                    ┌───────────────────────┐
                    │       Models          │
                    │  ┌─────────────────┐  │
                    │  │    Student      │  │
                    │  └─────────────────┘  │
                    │  ┌─────────────────┐  │
                    │  │     Grade       │  │
                    │  └─────────────────┘  │
                    └───────────────────────┘
```

## Key Design Principles

### 1. Dependency Injection
```
App creates → Database
App creates → Data Services (with Database injected)
App creates → Routes (with Data Services injected)
```

### 2. Single Responsibility
- **Routes**: Handle HTTP only
- **Data Services**: Handle business logic only
- **Models**: Handle data structure only
- **Database**: Handle persistence only

### 3. Composition Over Inheritance
- Data Services **have** a Database (composition)
- Data Services **use** Models (composition)
- Routes **use** Data Services (dependency injection)

### 4. Separation of Concerns
```
┌──────────────────┐
│     Routes       │  ← Presentation concern
├──────────────────┤
│  Data Services   │  ← Business concern
├──────────────────┤
│     Models       │  ← Data concern
├──────────────────┤
│    Database      │  ← Infrastructure concern
└──────────────────┘
```

## Request Flow Example

### Creating a Student

```
1. Browser
   ↓ POST /students/create
   
2. StudentRoutes.create_student()
   • Extracts form data
   • Calls service
   ↓
   
3. StudentService.create_student(name, email, ...)
   • Validates input (age > 0, email format, etc.)
   • Creates Student model instance
   • Checks business rules (name length, GPA range)
   ↓
   
4. Student.validate()
   • Validates data structure
   • Returns True/False with errors
   ↓
   
5. StudentService (continued)
   • Uses Database to execute INSERT
   • Returns (success, message, student_id)
   ↓
   
6. StudentRoutes (continued)
   • Flashes message to user
   • Redirects to student list
   ↓
   
7. Browser
   • Receives redirect
   • Shows success message
```

## Benefits of This Architecture

✅ **Testable** - Each layer can be tested independently  
✅ **Maintainable** - Changes in one layer don't affect others  
✅ **Scalable** - Easy to add new features  
✅ **Clear Dependencies** - Easy to understand the flow  
✅ **Reusable** - Data services can be used by different routes  
✅ **Flexible** - Easy to swap implementations (e.g., different database)  

## Comparison: Bad vs Good

### Bad (Anti-Pattern)
```
┌────────────────────────────────────┐
│       grades_page.py               │
│                                    │
│  • HTML generation                 │
│  • CSS styles                      │
│  • JavaScript code                 │
│  • SQL queries                     │
│  • Business logic                  │
│  • Validation                      │
│                                    │
│  All in ONE 1190-line file! 😱     │
└────────────────────────────────────┘
```

### Good (This Solution)
```
┌──────────┐  ┌────────────────────────────┐  ┌──────────┐
│ Routes   │→ │         Data Layer         │→ │ Database │
│ (64 ln)  │  │  ┌──────────────────────┐  │  │ (102 ln) │
│          │  │  │ Services (132 ln)    │  │  │          │
│          │  │  │ Models (43 ln)       │  │  │          │
│          │  │  └──────────────────────┘  │  │          │
└──────────┘  └────────────────────────────┘  └──────────┘

Clear separation with cohesive data layer! ✨
```

