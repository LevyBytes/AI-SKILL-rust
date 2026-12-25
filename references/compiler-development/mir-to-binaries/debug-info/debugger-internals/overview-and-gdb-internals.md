# Debugger internals: overview, and GDB's Rust support

It is the debugger's job to convert the debug info into an in-memory representation.
Both the interpretation of the debug info and the in-memory representation are arbitrary;
anything will do,
so long as meaningful information can be reconstructed while the program is running.
The pipeline from raw debug info to usable types can be quite complicated.

Once the information is in a workable format, the debugger front-end then must provide a way to
interpret and display the data, a way for users to interact with it, and an API for extensibility.

Debuggers are vast systems and cannot be covered completely here.
This section will provide a brief overview of the subsystems
directly relevant to the Rust debugging experience.

Microsoft's debugging engine is closed source, so it will not be covered here.

## GDB internals

GDB's Rust support lives at `gdb/rust-lang.h` and `gdb/rust-lang.c`.
The expression parsing support can be found in `gdb/rust-exp.h` and `gdb/rust-parse.c`

Source: [`debugger-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/debugger-internals.md), [`gdb-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/gdb-internals.md).
