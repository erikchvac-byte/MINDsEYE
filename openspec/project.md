# MINDsEYE Project Documentation

## Project Overview
MINDsEYE is a desktop mind mapping application built with Python and PyQt5, designed for personal brainstorming and visual organization of ideas.

### Key Features
- Interactive node creation and editing
- Drag-and-drop node positioning
- Connection edges between related nodes
- Save/load functionality (JSON format)
- Export capabilities (PNG, JPG)
- Zoom controls and keyboard shortcuts
- Clean, minimal interface design

### Main Goals
- Provide a simple, focused mind mapping tool
- Support personal brainstorming and note-taking
- Maintain a distraction-free user experience
- Enable easy sharing and export of mind maps

## Tech Stack
### Languages
- Python 3.6+

### Frameworks
- PyQt5 (GUI framework)
- Qt Graphics Framework (for node/edge rendering)

### Tools
- OpenSpec (spec-driven development)
- PowerShell (development scripts)
- Node.js (tooling integration)
- Git (version control)

## Project Conventions
### Coding Standards
- PEP 8 Python style guidelines
- 4-space indentation
- Descriptive variable and function names
- Type hints where appropriate
- Docstrings for all public methods

### Commit Guidelines
- Conventional commits format: `type(scope): description`
- Types: `feat`, `fix`, `refactor`, `docs`, `style`, `test`, `chore`
- Present tense imperative mood ("add feature" not "added feature")
- Limit subject line to 50 characters

### Releases
- Semantic versioning (MAJOR.MINOR.PATCH)
- Manual version bumping in code
- Release notes generated from commit history
- No automated release process currently

## Directory Structure
```
MINDsEYE/
├── src/                    # Main application source code
│   ├── main.py           # Application entry point
│   ├── mind_map_*.py     # Core classes (node, edge, scene, window)
├── openspec/              # Specification and change management
│   ├── changes/          # Active change proposals
│   ├── archive/          # Completed changes
│   └── project.md        # This file
├── .agent/               # AI assistant configurations
├── .claude/              # Claude AI integration
├── .continue/            # Continue AI integration
├── .opencode/            # OpenCode tool integration
├── .specify/             # PowerShell development scripts
└── .git/                 # Git repository
```

## Domain Context
MINDsEYE is a personal productivity tool focused on visual thinking and brainstorming. The application targets individual users who need to organize thoughts, plan projects, or create visual notes. It's not designed for collaborative mind mapping or enterprise use.

### Key Concepts
- **Nodes**: Individual text containers representing ideas
- **Edges**: Visual connections showing relationships between nodes
- **Scene**: The canvas containing all nodes and edges
- **Mind Map**: A complete diagram of interconnected ideas

## Important Constraints
### Technical Constraints
- Must run on Windows, macOS, and Linux
- Minimal external dependencies (only PyQt5 required)
- Single-file save format (JSON)
- No network connectivity required

### Design Constraints
- Keep the interface simple and uncluttered
- Prioritize ease of use over advanced features
- Maintain fast performance even with large mind maps
- Ensure accessibility for users with different abilities

## External Dependencies
- **PyQt5**: GUI framework and graphics rendering
- **Python Standard Library**: File I/O, JSON handling, basic utilities
- **System**: Native file dialogs and clipboard access

No external APIs, web services, or third-party libraries are required for core functionality.
