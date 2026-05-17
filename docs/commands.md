# Commands Reference

## `mimo review` — Code Review

```
Usage: mimo review [OPTIONS] [FILE]

Options:
  --code, -c TEXT          Paste code directly as string
  --lang, -l TEXT          Programming language (default: auto-detect)
  --focus, -f [bugs|security|performance|style|all]
                           Review focus area (default: all)
  --output, -o PATH        Save output to file
  --help                   Show this message and exit.
```

### Examples

```bash
# Review an entire file
mimo review app.py

# Review with security focus
mimo review app.py --focus security

# Review inline code snippet
mimo review --code "SELECT * FROM users WHERE id = " + user_id --focus security

# Save review report
mimo review app.py --output reports/review.md
```

---

## `mimo explain` — Code Explanation

```
Usage: mimo explain [OPTIONS] [FILE]

Options:
  --code, -c TEXT              Paste code directly as string
  --level, -l [beginner|intermediate|expert]
                               Explanation detail level (default: intermediate)
  --lang TEXT                  Output language: en/id/zh (default: en)
  --help                       Show this message and exit.
```

### Examples

```bash
# Explain a file
mimo explain algorithm.py

# Beginner-friendly explanation
mimo explain decorators.py --level beginner

# Expert-level explanation in Indonesian
mimo explain app.py --level expert --lang id
```

---

## `mimo generate` — Code Generation

```
Usage: mimo generate [OPTIONS] DESCRIPTION...

Options:
  --lang, -l TEXT              Target programming language (default: python)
  --style, -s [minimal|documented|production]
                               Code style (default: documented)
  --output, -o PATH            Save generated code to file
  --help                       Show this message and exit.
```

### Examples

```bash
# Generate Python code
mimo generate "REST API with FastAPI for blog posts CRUD"

# Generate TypeScript with production style
mimo generate "Redux store for e-commerce cart" --lang typescript --style production

# Generate and save directly
mimo generate "Dijkstra's shortest path algorithm" --lang python --output dijkstra.py
```

---

## `mimo chat` — Interactive Chat

```
Usage: mimo chat [OPTIONS]

Options:
  --context PATH     Load a file as context for the session
  --model TEXT       MiMo model to use (default: MiMo-7B-RL)
  --help             Show this message and exit.
```

### In-Chat Commands

| Command | Description |
|---------|-------------|
| `/help` | Show help |
| `/clear` | Clear history |
| `/context` | Show context file |
| `/model` | Show current model |
| `/exit` | Exit |

---

## `mimo models` — List Models

Shows all available MiMo models with their capabilities.

```bash
mimo models
```
