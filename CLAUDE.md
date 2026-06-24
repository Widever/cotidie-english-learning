# English Learning

A personal English-practice project. The learner writes "conversations" with an
AI teacher, asks for follow-up questions, and finishes a conversation to get it
reviewed and to track progress over time.

## Conventions

Conversations use **line-prefix tags**:

- `[ME] ` — the learner's turns. Write freely after the tag.
- `[TEACHER] ` — the teacher's questions.

The active conversation is a single file, `current_conversation.txt`, in the
project root. It exists only while a conversation is in progress and is deleted
once the conversation is finished and reviewed.

Finished conversations are archived under `conversations/` in folders named
`conversation-DD-MM-YYYY-HH`. Each finished folder contains exactly three files:
`conversation.txt`, `conversation_review.txt`, `progress_review.txt`.

## Procedures

| Procedure | How to run | Mechanism |
|---|---|---|
| Start a conversation | `python scripts/start_conversation.py` | deterministic script |
| Get a question from the teacher | `/get-question` | Claude Code skill (LLM) |
| Finish a conversation | `/finish-conversation` | skill orchestrating a script + reviews |

### Start a conversation
Creates `current_conversation.txt` seeded with the tag convention and an initial
`[ME] ` line. If a non-empty `current_conversation.txt` already exists, the
script asks whether to delete it or cancel.

### Get a question from the teacher
Reads the conversation (and, if present, the latest `progress_review.txt`) and
appends one `[TEACHER]` question plus a fresh `[ME] ` line for the learner to
continue. Append-only — existing text is never rewritten.

### Finish a conversation
1. `scripts/finish_conversation.py` creates the dated folder and copies the
   conversation into it as `conversation.txt`.
2. The teacher writes `conversation_review.txt` per `conversation_review_rules.txt`.
3. The teacher writes `progress_review.txt` per `progress_review_rules.txt`,
   analysing **all** past `conversation_review.txt` files cumulatively.
4. `current_conversation.txt` is deleted — but only after the reviews succeed.

## Rules files (editable)

- `conversation_review_rules.txt` — how to review a single conversation.
- `progress_review_rules.txt` — how to build the cumulative progress review.

Edit these to change how the teacher reviews and tracks progress; the skills
treat them as the source of truth.

## Layout

```
CLAUDE.md
conversation_review_rules.txt
progress_review_rules.txt
current_conversation.txt        # transient
scripts/
  start_conversation.py
  finish_conversation.py
conversations/
  conversation-DD-MM-YYYY-HH/
    conversation.txt
    conversation_review.txt
    progress_review.txt
.claude/skills/
  get-question/SKILL.md
  finish-conversation/SKILL.md
```
