# MINDsEYE

A simple desktop mind mapping application built with Python and PyQt5.

## Overview

MINDsEYE is an intuitive mind mapping tool designed for personal brainstorming, note-taking, and visual organization of ideas. It provides a clean, distraction-free interface for creating node-based diagrams that help you structure your thoughts.

## Features

- **Interactive Node Creation**: Click to add nodes and start typing your ideas
- **Drag-and-Drop Positioning**: Freely arrange nodes to create your perfect layout
- **Smart Connections**: Connect related ideas with visual edges
- **Save/Load Functionality**: Preserve your mind maps in JSON format
- **Export Capabilities**: Export your mind maps as PNG or JPG images
- **Zoom Controls**: Zoom in/out for better visibility of complex maps
- **Keyboard Shortcuts**: Speed up your workflow with convenient shortcuts
- **Clean Interface**: Minimal design that keeps you focused on your content

## Quick Start

### Prerequisites

- Python 3.6 or higher
- PyQt5

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/MINDsEYE.git
cd MINDsEYE
```

2. Install dependencies:
```bash
pip install PyQt5
```

3. Run the application:
```bash
python src/main.py
```

## Usage

1. **Create Nodes**: Double-click on empty space to create a new node
2. **Edit Text**: Click on a node and start typing to edit its content
3. **Connect Nodes**: Hold Ctrl and drag from one node to another to create a connection
4. **Move Nodes**: Click and drag nodes to reposition them
5. **Save Your Work**: Use `Ctrl+S` to save your mind map
6. **Export Image**: Use `File > Export` to save as PNG or JPG

## Project Structure

```
MINDsEYE/
├── src/
│   ├── main.py              # Main application entry point
│   ├── mind_map_node.py     # Node class implementation
│   ├── mind_map_edge.py     # Edge/connection class
│   ├── mind_map_scene.py    # Canvas management
│   └── mind_map_window.py   # Main window and UI
├── openspec/                # Specification and change management
├── .agent/                  # AI assistant configurations
├── .claude/                 # Claude AI integration
├── .continue/               # Continue AI integration
└── .opencode/               # OpenCode tool integration
```

## Development

This project uses a spec-driven development approach with the OpenSpec framework. All changes go through a proposal process:

1. **Proposal**: Create change specifications in `openspec/changes/`
2. **Review**: Discuss and refine proposals
3. **Implementation**: Apply approved changes
4. **Archive**: Move completed changes to archive

See the [OpenSpec documentation](openspec/AGENTS.md) for details on the development workflow.

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with PyQt5 for the GUI framework
- Inspired by the need for a simple, focused mind mapping tool
- Thanks to all contributors who help improve MINDsEYE