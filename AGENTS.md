# AGENTS.md

## Project overview
This is a school project: a Python command-line tool that checks whether a
user-entered password appears in a local wordlist.

## Guidance for contributors and coding agents
- Keep changes focused on this project and its stated purpose.
- Preserve the command-line interface unless a change is requested.
- Use the Python standard library when practical.
- Keep user-facing messages clear and beginner-friendly.
- Do not add features for collecting, saving, transmitting, or testing other
  people's passwords.
- Never print or log the password entered by the user.
- Do not add network requests or send password or wordlist contents anywhere.
- Treat the wordlist as a local input file; handle missing or unreadable files
  with a helpful message.

## Testing
- Run `python3 -m py_compile rockyouchecker.py` after Python changes.
- Test the program with a disposable sample wordlist, not a real password.
- Check both cases: a sample entry is present and a sample entry is absent.
- Check that a missing wordlist produces a clear error message.
- Do not include real passwords in tests, screenshots, or example output.

## Documentation
- Keep setup instructions consistent with the program's actual behavior.
- Clearly explain that a wordlist match is one limited check, not a complete
  password-security assessment.
- Document any changed requirements or command-line options.

## Safe-use boundaries
This project is for learning about password security and checking user-provided
passwords against a local wordlist.

- Use it only with passwords you own or have explicit permission to check.
- Keep checks local; do not add network transmission or remote checking.
- Do not add bulk checking, account-login attempts, or password collection.
- Do not store or log entered passwords.
- Keep the tool's purpose and limitations clear in its documentation.
