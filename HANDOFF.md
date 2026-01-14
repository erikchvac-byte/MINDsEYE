# MINDsEYE Project Handoff

## Quick Start

1. **Run the Application**:
   ```bash
   python src/main.py
   ```

2. **Install Dependencies** (if needed):
   ```bash
   pip install PyQt5
   ```

3. **Start Using**:
   - Double-click to create nodes
   - Click nodes to edit text
   - Ctrl+drag to connect nodes
   - Ctrl+S to save

---

## Project Overview

MINDsEYE is a desktop mind mapping application built with Python and PyQt5. It provides a simple, clean interface for creating visual node-based diagrams for brainstorming and note-taking.

### Core Architecture
- **src/main.py**: Main application entry point (422 lines)
- **MindMapNode**: Visual text containers
- **MindMapEdge**: Connections between nodes  
- **MindMapScene**: Canvas management
- **MindMapWindow**: Main UI window

### Technology Stack
- **Language**: Python 3.6+
- **GUI Framework**: PyQt5
- **File Format**: JSON for save/load
- **Export**: PNG, JPG support

## Development Workflow

This project uses **OpenSpec** for spec-driven development:

### 1. Change Proposal Process
```bash
cd openspec
# Create proposal in changes/ directory
# Follow existing proposal format
```

### 2. Implementation Steps
- Create change proposal
- Get approval/discussion
- Implement changes
- Apply using OpenSpec tools

### 3. Development Tools
- **OpenSpec**: Change management (`openspec/`)
- **Claude**: AI assistant integration (`.claude/`)
- **Continue**: AI assistant integration (`.continue/`)
- **OpenCode**: This tool (`.opencode/`)
- **Specify**: PowerShell scripts (`.specify/`)

## Key Files & Locations

### Application Code
- `src/main.py` - Main application (422 lines)
- Core classes in `src/` directory

### Documentation
- `README.md` - Project overview and usage
- `CONTRIBUTING.md` - Development guidelines
- `CHANGELOG.md` - Version history
- `LICENSE` - MIT license

### Project Management
- `openspec/project.md` - Detailed project spec
- `openspec/changes/` - Active change proposals
- `openspec/archive/` - Completed changes

### AI Tool Configurations
- `.agent/workflows/` - OpenSpec workflows
- `.claude/commands/` - Claude AI commands
- `.continue/` - Continue AI rules/prompts
- `.opencode/command/` - OpenCode commands

## Current State

### ✅ Completed
- Core mind mapping functionality
- Save/load system (JSON)
- Export to PNG/JPG
- Complete documentation set
- OpenSpec development framework
- AI tool integrations

### 🔄 Active Considerations
- LSP errors in main.py (PyQt5 attribute issues)
- Performance with large mind maps
- Export quality improvements

### 📋 Future Opportunities
- Collaborative editing features
- Advanced styling options
- Template library
- Import from other formats
- Web version

## Known Issues

### LSP Configuration
The main.py file shows LSP errors for PyQt5 attributes:
- `ItemIsMovable`, `ItemIsSelectable` flags
- Qt drawing methods (`setPen`, `drawRoundedRect`, etc.)
- Qt constants (`Qt.black`, `Qt.AlignCenter`)

These are likely false positives from the LSP not properly recognizing PyQt5's dynamic attributes. The application runs correctly despite these warnings.

### Performance
- Large mind maps may experience slowdowns
- Memory usage grows with node count
- Export quality could be improved

## Development Guidelines

### Code Style
- Follow PEP 8 Python guidelines
- 4-space indentation
- Descriptive naming conventions
- Type hints where appropriate
- Docstrings for public methods

### Commit Format
```
type(scope): description

Examples:
feat(ui): add node color selection
fix(save): correct file extension handling
docs(readme): update installation instructions
```

### Testing
- Currently manual testing only
- Test on multiple platforms if possible
- Verify save/load functionality
- Check export features

## User Support

### Common Tasks
- **Create Node**: Double-click empty space
- **Edit Text**: Click node and type
- **Connect Nodes**: Ctrl+drag between nodes
- **Move Nodes**: Click and drag
- **Save**: Ctrl+S
- **Export**: File → Export menu

### Troubleshooting
- Ensure PyQt5 is installed
- Check Python version (3.6+)
- Verify file permissions for save/load
- Restart application if UI becomes unresponsive

## Next Steps

### Immediate
1. Test application functionality
2. Verify save/load works correctly
3. Check export features
4. Review LSP configuration

### Short-term
1. Address any discovered bugs
2. Consider performance improvements
3. Evaluate user feedback
4. Plan next feature set

### Long-term
1. Implement collaborative features
2. Add advanced styling
3. Create template system
4. Develop web interface

---

**Project Status**: Ready for use and development
**Documentation**: Complete
**Development Framework**: Operational
**Next Review**: After initial testing phase

This handoff provides everything needed to understand, use, and continue developing the MINDsEYE project.