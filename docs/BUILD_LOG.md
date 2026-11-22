# JARVIS Build Log

## Session 01 - 15 November 2026

### Goal
Create the initial modular assistant and persistent memory.

### Deliverables
- Python project structure
- Assistant coordinator
- JSON-based memory service
- Save, recall, list and forget commands
- Unit tests

### Verification
- [ ] Python environment works
- [ ] All four unit tests pass
- [ ] Manual commands work
- [ ] Memory survives application restart

### Next Session
Add spoken responses using an offline text-to-speech
module, then evaluate microphone input.

# JARVIS v0.2 – Voice Output Integration

**Date:** 22 November 2026  
**Status:** Completed

### Features Implemented
- Integrated Windows SAPI5 text-to-speech using `pywin32`.
- Created the `SpeechService` module in `jarvis/speech.py`.
- Integrated voice output into the main application (`app.py`).
- Enabled multiple consecutive spoken responses.
- Added speech-related tests in `tests/test_speech.py`.

### Testing
- Verified multiple consecutive speech outputs.
- Tested speech functionality independently.
- Tested voice responses through `python app.py`.
- Confirmed that Jarvis produces both terminal text and audible responses.

### GitHub
- Changes committed and pushed to the remote repository.
- Milestone: JARVIS v0.2 – Voice Output Integration.

### Next Milestone: JARVIS v0.3
- Improve natural-language command understanding.
- Enhance conversational responses.
- Introduce more flexible command handling.
- Improve error handling and test coverage.