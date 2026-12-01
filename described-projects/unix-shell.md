# Unix Shell in C

**Course:** CS 374, Operating Systems I (Winter 2025) · **Language:** C (POSIX)

> This is a course assignment that's reused from term to term, so the source code isn't posted publicly. **Code is available on request.**

A working command-line shell for Unix-like systems, about 500 lines of C, built directly on POSIX system calls.

## Features

- **Command execution.** Parses a command line into a command and up to 512 arguments, then runs programs found on the user's `PATH` by forking a child process and calling `execvp`.
- **Built-in commands.** `exit` (cleans up any running background processes), `cd` (changes directory, defaulting to `$HOME`) and `status` (reports the exit value or terminating signal of the last foreground process).
- **I/O redirection.** Redirects input and output with `<` and `>`, using `open` and `dup2`, and reports an error when a file can't be opened.
- **Background processes.** Commands ending in `&` run in the background. The shell prints each background process ID when it starts and reports its exit status when it finishes, reaping it with `waitpid` and `WNOHANG`. Background processes that aren't redirected read from and write to `/dev/null`.
- **Signal handling.**
  - `Ctrl-C` (SIGINT) is ignored by the shell and by background children, but ends the current foreground child, and the shell reports which signal ended it.
  - `Ctrl-Z` (SIGTSTP) toggles a **foreground-only mode**, in which `&` is ignored, with a message each time the mode changes.
- **Comments and blank lines** are ignored.

## Skills shown

Process creation and management (`fork`, `execvp`, `waitpid`), file descriptors and redirection (`open`, `dup2`), custom signal handlers with `sigaction`, and careful manual memory management and string parsing in C.
