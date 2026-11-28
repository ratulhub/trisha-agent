# TRISHA AUTONOMY AUDIT

## 1. Executive Summary
This document provides a technical audit of TRISHA, explaining why the assistant exhibited "lazy", half-completed execution during complex web tasks (such as visiting Daffodil University's website to extract and summarize CSE admission details), and outlining the concrete architectural changes required.

---

## 2. Current Execution Flow & Runtime Path

The runtime path from user voice command to execution currently operates as follows:

```
Microphone Audio (sounddevice 16kHz PCM)
  │
  ▼
main.py: _listen_audio() callback
  │
  ▼
main.py: _send_realtime() -> WebSocket to Gemini Live API
  │
  ▼
Gemini Live Server (models/gemini-3.1-flash-live-preview)
  │
  ├── Parses intent and issues tool call (e.g. browser_control: go_to)
  │
  ▼
main.py: _receive_audio() receives response.tool_call
  │
  ▼
main.py: _execute_tool(fc)
  │
  ├── Dispatches to core.action_loader -> actions.browser_control.go_to(url)
  ├── browser_control navigates Playwright to the homepage
  └── Returns string: "Opened: https://daffodilvarsity.edu.bd"
  │
  ▼
main.py: session.send_tool_response(function_responses) -> WebSocket to Gemini Live
  │
  ▼
Gemini Live Server:
  ├── Receives tool response: "Opened: https://daffodilvarsity.edu.bd"
  ├── Generates verbal response: "আমি ড্যাফোডিল ইউনিভার্সিটির ওয়েবসাইটে গিয়েছি... তথ্য বের করে দিচ্ছি।"
  └── Emits response.server_content.turn_complete = True
  │
  ▼
main.py: _receive_audio():
  ├── Processes turn_complete
  ├── Drains audio output through _play_audio()
  └── Sets UI state back to "LISTENING"
  │
  ▼
[EXECUTION TERMINATES PREMATURELY]
  The assistant is now silent, listening for user input.
  No secondary tool call is made.
  The actual CSE admission information is NEVER searched, extracted, or delivered.
```

---

## 3. The Turn-Completion Trap & Root Causes

