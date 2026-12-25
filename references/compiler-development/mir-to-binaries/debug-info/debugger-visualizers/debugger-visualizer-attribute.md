# The `#![debugger_visualizer]` attribute

[This attribute](../../../../language/attributes/debugger/the-debugger-visualizer-attribute.md#the-debugger_visualizer-attribute) allows Rust library authors to include pretty printers for their
types within the library itself.
These pretty printers are of the same format as typical
visualizers, but are embedded directly into the compiled binary.
These scripts are loaded automatically by the debugger, allowing a seamless experience for users.
This attribute currently works for GDB and natvis scripts.

GDB python scripts are embedded in the `.debug_gdb_scripts` section of the binary ([more info](https://sourceware.org/gdb/current/onlinedocs/gdb.html/dotdebug_005fgdb_005fscripts-section.html)).
Rustc accomplishes this in [`rustc_codegen_llvm/src/debuginfo/gdb.rs`](https://github.com/rust-lang/rust/blob/main/compiler/rustc_codegen_llvm/src/debuginfo/gdb.rs).

Natvis files can be embedded in the PDB debug info using the [`/NATVIS` linker option](https://learn.microsoft.com/en-us/cpp/build/reference/natvis-add-natvis-to-pdb?view=msvc-170),
and have the [highest priority](https://learn.microsoft.com/en-us/visualstudio/debugger/create-custom-views-of-native-objects?view=visualstudio#BKMK_natvis_location) when a type is resolving which visualizer to use.
The files specified by the attribute are collected into
[`CrateInfo::natvis_debugger_visualizers`](https://github.com/rust-lang/rust/blob/e0e204f3e97ad5f79524b9c259dc38df606ed82c/compiler/rustc_codegen_ssa/src/lib.rs#L212) which are then added as linker arguments in
[`rustc_codegen_ssa/src/back/linker.rs`](https://github.com/rust-lang/rust/blob/main/compiler/rustc_codegen_ssa/src/back/linker.rs#L1106)

LLDB is not currently supported, but there are a few methods that could potentially allow support in
the future.
Officially, the intended method is via a [formatter bytecode](https://lldb.llvm.org/resources/formatterbytecode.html).
This was created to offer a comparable experience to GDB's,
but without  the safety concerns associated with embedding an entire Python script.
The opcodes are limited, but it works with `SBValue` and `SBType`
in roughly the same way as Python visualizer scripts.
Implementing this would require writing some sort of DSL/mini compiler.

Alternatively, it might be possible to copy GDB's strategy entirely: create a bespoke section in the
binary and embed a python script in it.
LLDB will not load it automatically, but the Python API does
allow one to access the [raw sections of the debug info](https://lldb.llvm.org/python_api/lldb.SBSection.html#sbsection).
With this, it may be possible to extract the Python script from our bespoke section
and then load it in during the startup of Rust's visualizer scripts.

Source: [`debugger-visualizers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/debugger-visualizers.md#debugger_visualizer).
