# LangGraph Greeting Demo

A minimal Python project that demonstrates a sequential LangGraph workflow with a typed state, two nodes, graph compilation, invocation, and graph visualization.

## What the program does

`main.py` builds this workflow:

```text
START -> greeting1 -> greeting2 -> END
```

1. `greeting1` reads `name` from the graph state and creates:
   ```text
   hello <name> , how are you
   ```
2. `greeting2` ignores the current state and replaces the greeting with a hardcoded Rahul greeting:
   ```text
   hello rahul, how are you
   ```
3. The compiled graph is invoked with `{"name": "Devesh"}`.
4. The final state is printed.
5. An ASCII graph diagram is printed.
6. A Mermaid PNG diagram is written to `graph.png`.

Because `greeting2` overwrites the greeting and does not use the incoming `name`, the current final output is:

```python
{'name': 'Devesh', 'greeting': 'hello rahul, how are you'}
```

The existing `graph.png` in the repository is the generated visualization for the current graph.

## Project structure

```text
LangGraph/
|-- main.py          # LangGraph state, nodes, edges, invocation, and visualization
|-- requirements.txt # Python dependencies
|-- graph.png        # Generated Mermaid PNG graph visualization
|-- Dockerfile       # Incomplete Docker configuration (currently not buildable)
|-- graph/           # Local Python virtual environment created with Python 3.12
`-- README.md
```

## Requirements

- Python 3.12 recommended
- `pip`
- Network access may be required when `draw_mermaid_png()` requests Mermaid rendering

The project dependencies are:

- `langgraph` - state graph construction and execution
- `grandalf` - ASCII graph layout/rendering

## Setup

From the project directory, create a virtual environment:

```powershell
py -3.12 -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

The repository also contains a local virtual environment at `graph/`, created with Python 3.12. It can be activated with:

```powershell
.\graph\Scripts\Activate.ps1
```

However, a fresh environment is recommended because the existing `graph/` environment contains an absolute Python home path from the machine on which it was created.

## Run

```powershell
python main.py
```

The command prints:

1. The final graph state
2. An ASCII representation of the graph
3. The result returned by Mermaid PNG generation

It also creates or overwrites `graph.png`.

## Code overview

### State

`State` is a `TypedDict` with:

- `name: str`
- `greeting: str`

The graph state is passed between nodes. Each node returns a dictionary containing state fields to update.

### Nodes

- `greeting_node1(state)` reads `state["name"]` and sets `greeting`.
- `greeting_nodel2(state)` does not read state and sets a hardcoded greeting for `rahul`.

The second node's name contains a typo (`greeting_nodel2`), but it is only an internal Python function name; the graph node is registered as `"greeting2"`.

### Graph

`StateGraph(State)` creates the graph builder. Edges are added in this order:

```text
START -> greeting1 -> greeting2 -> END
```

`builder.compile()` produces the executable graph, and `graph.invoke({"name": "Devesh"})` runs it.

### Visualization

- `graph.get_graph().draw_ascii()` prints a text diagram.
- `graph.get_graph().draw_mermaid_png(output_file_path="graph.png")` renders and saves a PNG.

The PNG rendering may depend on Mermaid rendering availability and network access.

## Current limitations

- The second node always uses `rahul`; it does not preserve or use the incoming name.
- The input name is hardcoded as `"Devesh"` in `main.py`.
- The script runs immediately at import time because execution is not protected by `if __name__ == "__main__":`.
- There is no CLI, API, tests, logging, or environment-variable configuration.
- The existing `Dockerfile` is incomplete:
  - `FROM` is invalid (`FROM 3.12-slim` should normally be `FROM python:3.12-slim`)
  - `COPY requirements.txt` has no destination
  - `RUN` has no command
  - No `COPY main.py`, dependency installation, or `CMD`/`ENTRYPOINT` is present

The Dockerfile is not currently buildable or runnable.

## Extending the demo

Common next changes include:

- Make `greeting2` use `state["name"]` instead of hardcoding `rahul`.
- Accept a name from the command line or an interactive prompt.
- Move execution under `if __name__ == "__main__":`.
- Add tests for the initial state, each node, and the final graph output.
- Complete the Dockerfile with a valid Python base image, dependency installation, source copy, and start command.