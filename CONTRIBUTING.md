# Contributing to MINDsEYE

Thank you for your interest in contributing to MINDsEYE! This document provides guidelines and information for contributors.

## Development Workflow

MINDsEYE uses a spec-driven development approach with the OpenSpec framework. All changes must go through a proposal process before implementation.

### 1. Propose Changes

Before making any changes, create a proposal using the OpenSpec framework:

```bash
# Navigate to the openspec directory
cd openspec

# Create a new change proposal
# (Follow the existing proposal format in the changes/ directory)
```

Your proposal should include:
- Clear description of the change
- Rationale for why it's needed
- Implementation approach
- Any breaking changes or considerations

### 2. Review and Refine

Proposals are reviewed and discussed before approval. Be prepared to:
- Answer questions about your approach
- Consider alternative solutions
- Refine your proposal based on feedback

### 3. Implementation

Once approved, implement your changes:
- Follow the coding standards outlined below
- Test your changes thoroughly
- Update documentation as needed

### 4. Apply Changes

Use the OpenSpec tools to apply your changes:
```bash
# Apply approved changes
openspec apply <change-id>
```

## Coding Standards

### Python Guidelines

- Follow PEP 8 style guidelines
- Use 4 spaces for indentation (no tabs)
- Limit lines to 79 characters where practical
- Use descriptive variable and function names
- Add type hints for function parameters and return values
- Include docstrings for all public classes and methods

### Code Organization

- Keep classes focused on single responsibilities
- Use clear separation between UI and business logic
- Organize imports (standard library, third-party, local)
- Add comments for complex or non-obvious code

### Example Code Style

```python
from typing import List, Optional
from PyQt5.QtWidgets import QGraphicsItem


class MindMapNode(QGraphicsItem):
    """Represents a single node in a mind map.
    
    A node contains text that can be edited and positioned
    on the mind map canvas.
    """
    
    def __init__(self, text: str = "", parent: Optional[QGraphicsItem] = None) -> None:
        """Initialize a new mind map node.
        
        Args:
            text: Initial text content for the node
            parent: Parent graphics item (optional)
        """
        super().__init__(parent)
        self._text = text
        self._setup_appearance()
    
    def set_text(self, text: str) -> None:
        """Update the node's text content.
        
        Args:
            text: New text content
        """
        if self._text != text:
            self._text = text
            self.update()
```

## Testing

### Manual Testing

MINDsEYE currently relies on manual testing. When contributing:

- Test your changes on different platforms if possible
- Verify existing functionality still works
- Test edge cases and error conditions
- Check performance with larger mind maps

### Testing Checklist

- [ ] Application starts without errors
- [ ] New features work as expected
- [ ] Existing features are not broken
- [ ] Save/load functionality works
- [ ] Export functionality works
- [ ] UI is responsive and usable

## Submitting Changes

### Before Submitting

1. Ensure your code follows the style guidelines
2. Test thoroughly on your development machine
3. Update any relevant documentation
4. Make sure your change proposal is approved

### Git Commits

Use conventional commit format:
```
type(scope): description

[optional body]

[optional footer(s)]
```

Types:
- `feat`: New features
- `fix`: Bug fixes
- `refactor`: Code refactoring without functional changes
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat(ui): add node color selection
fix(save): correct file extension handling
docs(readme): update installation instructions
```

## Bug Reports

When reporting bugs, please include:

1. **Description**: Clear description of the issue
2. **Steps to Reproduce**: Detailed steps to reproduce the bug
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**: 
   - Operating system
   - Python version
   - PyQt5 version
6. **Additional Context**: Any other relevant information

## Feature Requests

For feature requests:

1. Check if there's already an existing proposal
2. Create a new proposal in the OpenSpec format
3. Include:
   - Use case description
   - Why the feature is needed
   - Suggested implementation approach
   - Any UI/UX considerations

## Development Setup

### Prerequisites

- Python 3.6 or higher
- Git
- PyQt5

### Setup Steps

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/MINDsEYE.git
   cd MINDsEYE
   ```
3. Install dependencies:
   ```bash
   pip install PyQt5
   ```
4. Run the application to verify setup:
   ```bash
   python src/main.py
   ```

### Development Tools

The project includes several development tool configurations:

- **OpenSpec**: Change proposal and management
- **Claude**: AI assistant integration
- **Continue**: AI assistant integration
- **Specify**: PowerShell development scripts

See the respective directories for configuration details.

## Community Guidelines

### Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Consider different perspectives and experiences

### Getting Help

- Check existing documentation first
- Look at previous proposals for similar changes
- Ask questions in proposal discussions
- Be patient with response times

Thank you for contributing to MINDsEYE! Your contributions help make this project better for everyone.