---
name: finish-conversation
description: Finish the active English-learning conversation - archive it into a dated folder, write the conversation review and the cumulative progress review, then delete current_conversation.txt. Use when the user says they are done with the conversation.
---

# Finish conversation

Archives the active conversation and produces the two review files. Order
matters: archive first, write both reviews, and only delete the working file
once everything succeeded.

## Steps

1. **Archive (deterministic).** Run:

   ```
   python scripts/finish_conversation.py
   ```

   This creates `conversations/conversation-DD-MM-YYYY-HH/` and copies the
   conversation into it as `conversation.txt`. The **last printed line** is the
   created folder path — capture it as `<FOLDER>`. If the script exits with an
   error (e.g. empty conversation), report it and stop.

2. **Conversation review (LLM).**
   - Read `conversation_review_rules.txt`.
   - Read `<FOLDER>/conversation.txt`.
   - Write the review following those rules to `<FOLDER>/conversation_review.txt`.

3. **Progress review (LLM).**
   - Read `progress_review_rules.txt`.
   - Read **every** `conversations/*/conversation_review.txt` (including the one
     you just wrote in step 2), ordered by folder name, oldest first.
   - Write the cumulative analysis following those rules to
     `<FOLDER>/progress_review.txt`.

4. **Clean up.** Only after both review files exist, delete
   `current_conversation.txt` from the project root.

5. **Report.** Give the user a short summary: the folder created, the estimated
   level, and the top 2-3 things to focus on next.

## Rules

- Do not delete `current_conversation.txt` if step 1, 2, or 3 failed — leave it
  so no work is lost.
- Follow the rules files as the source of truth for review structure; if a rules
  file was edited, respect the new instructions.
- The finished folder must end up containing exactly three files:
  `conversation.txt`, `conversation_review.txt`, `progress_review.txt`.
