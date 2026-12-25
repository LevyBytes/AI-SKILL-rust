# Debugger internals: LLDB and GDB

- Open when asking what a debugger does with debug info, or where GDB parses Rust expressions. [Debugger internals: overview, and GDB's Rust support](overview-and-gdb-internals.md).
- Open when asking why LLDB treats Rust types as C++ and what a `TypeSystemRust` would take. [LLDB internals: plugins, Rust support and `TypeSystemClang`](lldb-plugins-and-type-system-clang.md).
- Open when `DWARFASTParser` or `PdbAstBuilder` produces a wrong type, field or enum variant. [LLDB internals: DWARF vs PDB and debug node parsing](lldb-debug-node-parsing.md).
- Open when implementing the `TypeSystem` interface that owns types and reports their fields and children. [LLDB internals: type systems](lldb-type-systems.md).
- Open when an expression typed at the prompt fails, or built-in C++ formatters could replace Python scripts. [LLDB internals: expression parsing and `Language` plugins](lldb-expression-and-language-plugins.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
