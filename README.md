# Lab Planner

A scheduling prototype for research teams that share people, instruments and experiment dependencies.

[Run locally](#quick-start) · [Try the workflow](#try-the-workflow) · [Implementation](#how-it-works) · [Limitations](#current-scope)

Start with the fictional optics lab. Choose a task with an unfinished prerequisite, complete the prerequisite, then check when the researchers and instrument are available together. Switch demo roles to see who has checked out the microscope.

## What it does

- **Plan across projects.** Advisors create projects, assign tasks to one or more members, and set prerequisites. The task list opens each task alongside its estimated completion date, assignees, and documentation.
- **Schedule around people and equipment.** The estimator looks for shared free time across all assignees and the selected instrument. Scheduling and completion are blocked until prerequisites are complete. Current assignees can add collaborators and confirm a new slot if the team changes.
- **Track instruments and materials.** The shared equipment sheet displays location, current user, and linked tasks. Checking an item out shows the member's name. A separate Yet to buy section tracks expected arrivals and moves items into inventory when received.
- **Find references and prior work.** Each task shows matching papers, protocols, lab notes, and completed tasks. An optional local Ollama model can use retrieved excerpts to answer questions and suggest follow-up work.

## Why it exists

A task can be ready on paper and still be impossible to run because its prerequisite is unfinished, the researcher is booked, or the instrument is already reserved. Lab Planner brings those constraints into the same view. It keeps the estimate visible so a team can discuss it before confirming time.

## Tech stack

| Area | Tools |
| --- | --- |
| Interface | HTML, CSS, JavaScript |
| Local API and persistence | Python standard library, SQLite |
| Document retrieval | SQLite FTS5 with BM25 ranking |
| Optional model | Ollama over a local HTTP connection |
| Optional tool access | MCP Python SDK and local stdio |

## Quick start

Requires Python 3 with SQLite FTS5. The default web app needs no Python packages.

```bash
python3 app.py
```

Open `http://127.0.0.1:8765`. Use the member tiles to switch between the advisor and researcher demo roles. The app creates a local SQLite database and seeds an optics project with fictional data. Set `LAB_PORT` to use a different port.

## Try the workflow

1. Open **Collect microscope images**. It starts blocked by **Prepare calibration target**.
2. Follow the prerequisite link and mark the calibration task complete as Ada or Mia. Return to the microscope task to see its estimated completion time.
3. Open **Equipment sheet** and check out the microscope. Switch to another demo user to see the name on the same row. Switch back to release it.
4. As an advisor, open **Lab library** and import paper text or Markdown. Open a relevant task to see matching excerpts, or ask the research assistant a focused question.

## How it works

- SQLite stores projects, tasks, prerequisite edges, reservations, equipment use, and documents. Scheduling and checkout changes run inside write transactions. Dependency edits reject cycles.
- The schedule uses one-hour weekday slots in the server's local timezone. It excludes an assignee's existing task reservations and overlapping instrument bookings, and can span multiple days. The browser polls for updates while visible.
- The library indexes text in chunks. Retrieval ranks matches against the selected task and question. When a model is configured, the app passes selected excerpts and source IDs to Ollama. New documents become searchable without retraining.

### Optional local model and MCP

Run Ollama locally, then set `LAB_OLLAMA_MODEL` to the name of an installed model before starting the app. With the model off, the assistant returns matching excerpts. [Ollama API documentation](https://docs.ollama.com/api/generate)

For a trusted local MCP host, install `mcp>=2,<3` in a virtual environment and configure the host to launch `mcp_server.py` with that environment's Python. The three read-only tools expose prerequisites, schedule estimates, and research sources.

## Project files

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Local web server, permissions, scheduling, and corpus search |
| [index.html](index.html) | Task workspace, research prompt, and equipment sheet |
| [mcp_server.py](mcp_server.py) | Optional read-only MCP tools |

## Current scope

The member switch is a local demo of permissions. Hosted use requires actual authentication and workspace isolation. The prototype imports text and Markdown. Google Drive sync, PDF extraction, and the DeepSpace SDK port are separate work. The sample corpus is fictional.

[Arundhati Singh](https://github.com/arundhatisingh17)
