# Lecture notes: debugging support in the Rust compiler

- Open when the basic terms are new, before reading how rustc supports each tool. [Debugging support lecture: debuggers, DWARF and CodeView](debuggers-dwarf-and-codeview.md).
- Open when asking how GDB prints Rust types, reads enum tags from DWARF or dissects a trait object. [Supported debuggers: GDB's Rust expression parser and extensions](gdb-expression-parser-and-extensions.md).
- Open when comparing the amount of Rust that LLDB and GDB can parse, or asking about LLDB's plugin limits. [Supported debuggers: LLDB's Rust expression parser](lldb-expression-parser.md).
- Open when custom visualizations embedded in a PDB must show up, be turned off with `strip` or be added by a crate. [Supported debuggers: WinDbg/CDB and Natvis](windbg-cdb-and-natvis.md).
- Open when Rust types are mapped to existing or extended DWARF concepts. [Debugging support lecture: DWARF and `rustc`](dwarf-and-rustc.md).
- Open when macOS code signing, trait debug info, name demangling or compiler-backed expressions come up. [Debugging support lecture: missing pieces and future work](missing-and-planned-support.md).
- Open when new information needs changes in LLVM's DI builder, rustc and the debuggers in turn. [Debugging support lecture: process for a debug info change](changing-debug-info-through-llvm.md).
- Open when a debugger must verify that a source file matches the executable, by an MD5, SHA1 or SHA256 hash. [Source file checksums in debug info](source-file-checksums.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
