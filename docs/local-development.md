# Local development

## Setup

1. Install Python 3.12 and Git using your platform's usual method.
2. Confirm the version with `python3 --version`.
3. Clone the repository and run `bash scripts/check.sh` from its folder.

No packages or virtual environment are needed. On Windows, `python` or `py -3.12`
may replace `python3`, and `check.sh` needs Git Bash or WSL.

## VS Code

1. **Open:** choose *File → Open Folder* and select the repository folder.
2. **Extensions:** accept the recommendations (Python, Pylance, Python Debugger).
3. **Interpreter:** press `Ctrl+Shift+P` (`Cmd+Shift+P` on macOS), run
   *Python: Select Interpreter* and pick Python 3.12.
4. **Exercise:** open a file under a sheet's `tasks/` folder, for example
   `python_fundamentals/sheet_01_control_flow_and_strings/tasks/`.
5. **Run:** use the run button above the editor, or `python3 path/to/file.py` in the
   integrated terminal.

The workspace settings give four-space indentation, an 88-column ruler, UTF-8, LF,
a final newline and trimmed trailing whitespace. No formatter runs on save.

## Debugging

1. Click left of a line number to add a breakpoint.
2. Open the menu beside the run button and choose *Python Debugger: Debug Python
   File*.
3. Inspect values in the *Variables* panel, add expressions under *Watch*, or hover
   over a name.

| Action | Key |
| --- | --- |
| Continue | `F5` |
| Step over | `F10` |
| Step into | `F11` |
| Step out | `Shift+F11` |
| Stop | `Shift+F5` |

The *Call Stack* panel shows how execution reached the current line, which is useful
for recursion. To debug a test, open the *Testing* view and use its debug action.
