# Re-recording the README clip

The clip is a scripted terminal recording made with [VHS](https://github.com/charmbracelet/vhs).

Install the tools once (macOS):

```
brew install vhs python@3.12
```

Re-record from the repository root:

```
vhs docs/media/tapes/install.tape
```

The tape installs `noun-probe` from PyPI into a throwaway virtual environment and runs it with a real AI (xAI Grok). It needs:

- network access;
- `XAI_API_KEY` in the file the tape reads inside its hidden setup (edit the path in `install.tape` if yours differs).

The key is read inside the hidden part of the tape. It is never shown, typed on screen or committed.

Before committing a new `install.gif`, look at every frame. The clip may show only the commands, `demo.py`, the one-line summary and the credit lines. Delete any take that shows anything else and record again.
