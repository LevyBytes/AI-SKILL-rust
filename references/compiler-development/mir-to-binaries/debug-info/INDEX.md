# Debug info and debuggers

- Open when asking which layer causes wrong debugger output, or how LLVM turns debug records into DWARF or CodeView. [Debug info: from rustc through LLVM to the debugger](debug-info-pipeline.md).
- Open when inspecting a `*-gnu` or `*-msvc` binary with tools such as gimli, or asking what CodeView can express for Rust types. [Debug info formats: DWARF and PDB/CodeView](dwarf-and-pdb-formats.md).
- Open when comparing how much native Rust support, which formats and which visualizer scripts each debugger has. [Debuggers: GDB, LLDB and CDB support in Rust](supported-debuggers.md).
- Open when rustc must describe pointers, enums, generics or type names to LLVM's `DIBuilder`. [Rust codegen of debug info](rust-codegen/INDEX.md).
- Open when tracing how a debugger itself parses debug info and evaluates expressions. [Debugger internals: LLDB and GDB](debugger-internals/INDEX.md).
- Open when pretty printers for Rust types must be written, sped up or loaded. [Debugger visualizers](debugger-visualizers/INDEX.md).
- Open when adding, converting or debugging tests of what a debugger prints. [Testing debug info](debug-info-tests/INDEX.md).
- Open when background from Tom Tromey's talk on GDB, LLDB, DWARF and changing debug info is wanted. [Lecture notes: debugging support in the Rust compiler](debugging-support-lecture/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
