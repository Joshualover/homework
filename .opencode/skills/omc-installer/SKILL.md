---
name: omc-installer
description: Help users install and configure oh-my-claudecode plugin for Claude Code. Use when user needs to install OMC (omc), set up the multi-agent orchestration system, or get help with /plugin marketplace add and /plugin install commands.
---

# Oh-My-ClaudeCode Installer

A smart assistant for installing and configuring the oh-my-claudecode plugin, a multi-agent orchestration system that powers Claude Code with advanced AI capabilities.

## Installation Process

### Step 1: Add Marketplace Repository

User runs:
```bash
/plugin marketplace add https://github.com/Yeachan-Heo/oh-my-claudecode
```

**Expected outcome:** The plugin is added to the marketplace.

### Step 2: Install Plugin

User runs:
```bash
/plugin install oh-my-claudecode
```

**Expected outcome:** Plugin is installed and ready to use.

### Step 3: Initial Setup

User runs:
```bash
/oh-my-claudecode:omc-setup
```

**What happens:**
- Configures the plugin
- Sets up intelligent defaults
- Initializes the agent system

## Quick Start Examples

After installation, user can start building immediately:

### Example 1: Simple Task
```
build a todo list app with create, read, update, delete operations
```

### Example 2: Code Refactoring
```
refactor the authentication module to use JWT tokens
```

### Example 3: API Development
```
create a REST API for managing user profiles
```

### Example 4: Full-Stack Application
```
build an e-commerce platform with cart, checkout, and admin panel
```

## Key Concepts

### Multi-Agent System
- 32 professional agents for architecture, research, design, testing, and data science
- Intelligent delegation: chooses the best agent for each task
- Natural language interface: describe what you want, not how to do it

### Execution Modes

Choose based on task type:

| Mode | When to Use | Characteristics |
|------|-------------|-----------------|
| **Autopilot** | Quick tasks, full automation | Fast, single-pass execution |
| **Ralph** | Complex, must-complete tasks | Persistent, won't give up until done |
| **Ultrawork** | Heavy parallelization | Maximum parallel agent execution |
| **Ecomode** | Budget-conscious projects | Fast + 30-50% token savings |
| **Swarm** | Multiple independent tasks | Coordinated parallel execution |

### Magic Keywords (Optional Shortcuts)

```
autopilot: <task>      # Fast, automatic execution
ralph: <task>          # Persistent, guaranteed completion
ulw <task>             # Maximum parallelization
eco: <task>            # Cost-optimized execution
plan <task>            # Planning phase
```

### HUD Status Bar

After starting a task, the HUD (Heads-Up Display) shows:
- Active agents running
- Task progress
- Token usage
- Status messages

Use the HUD to monitor execution and understand what's happening under the hood.

## Troubleshooting

### Installation Fails

**Check:**
1. Claude Code CLI is installed and working
2. Node.js >= 20.0.0 is installed
3. Network connection is available

**Common fixes:**
- Re-run `/plugin marketplace add` and `/plugin install`
- Check for errors in Claude Code logs

### Plugin Not Found

**Solution:**
```bash
/plugin marketplace list
/plugin install oh-my-claudecode
```

### Setup Fails

**Solution:**
```bash
/oh-my-claudecode:omc-setup
```

## Resources

- [Official Documentation](https://yeachan-heo.github.io/oh-my-claudecode-website)
- [GitHub Repository](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [Migration Guide](https://github.com/Yeachan-Heo/oh-my-claudecode/blob/main/docs/MIGRATION.md)
