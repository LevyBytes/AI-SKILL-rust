# Testing debug info

- Open when asking what the suite covers and how its rewrite is progressing. [Debug info tests: what they check](what-the-tests-check.md).
- Open when replacing `lldb-command` and `lldb-check` pairs with a `$DEBUGGER-repr` line. [Debug info tests: the `repr` directive and converting tests](repr-directive.md).
- Open when the schema of the saved JSON data changes, or a field cannot be stored. [Debug info tests: serializing `TargetData`](target-data-serialization.md).
- Open when a variable's saved type or children differ from the debugger's and the mismatch report must be understood. [Debug info tests: `--bless` and the check logic](bless-and-check-logic.md).
- Open when a version directive must hold for Xcode's fork as well as the upstream release. [Debug info tests: Apple and LLVM LLDB versions](lldb-versioning.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
