# Vision

## Purpose
Help users learn one basic password-security concept by checking whether a
password they enter matches an entry in a local wordlist.

## Intended users
Students and other people learning about password safety who are running the
tool locally for their own awareness.

## What the project does
- Prompts for a password without displaying it as it is typed.
- Checks for an exact match in the configured local wordlist.
- Reports whether a match was found.
- Explains relevant setup or file-reading errors.

## What the project does not do
- It does not prove that a password is secure when no match is found.
- It does not check passwords against online services or accounts.
- It is not intended for testing passwords belonging to other people.
- It does not need to store or transmit entered passwords.

## Design principles
- Keep the tool small and understandable for a school project.
- Make limitations and safe-use expectations clear.
- Avoid retaining sensitive input.
- Prefer clear errors over unexplained failures.

## Possible future improvements
- Let the user select a local wordlist path.
- Add automated tests using temporary, made-up sample data.
- Improve setup instructions for different Linux distributions.
- Explain further why a “not found” result does not guarantee password strength.
- Add a graphical user interface that checks passwords locally and does not save or transmit them.
- Explore a web version only if it can protect entered passwords and clearly explain how the check works.

## Success criteria
A new user can understand the tool's purpose, configure the local wordlist,
run a basic check, and understand what the result does—and does not—mean.
