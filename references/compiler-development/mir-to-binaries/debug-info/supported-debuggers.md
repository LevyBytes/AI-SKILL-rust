# Debuggers: GDB, LLDB and CDB support in Rust

Rust supports 3 major debuggers: GDB, LLDB, and CDB.
Each has its own set of requirements,
limitations, and quirks.
This unfortunately creates a large surface area to account for.

> NOTE: CDB is a proprietary debugger created by Microsoft.
> The underlying engine also powers WinDbg, KD, the Microsoft C/C++ extension for VSCode,
> and part of the Visual Studio Debugger.
> In these docs, it will be referred to as CDB for consistency

While GDB and LLDB do offer facilities to natively support Rust's value layout, this isn't
completely necessary.
Rust currently outputs debug info very similar to that of C++, allowing
debuggers without Rust support to work with a slightly degraded experience.
More detail will be included in later sections,
but here is a quick reference for the capabilities of each debugger:

| Debugger | Debug Info Format | Native Rust support | Expression Style | Visualizer Scripts |
| --- | --- | --- | --- | --- |
| GDB | DWARF | Full | Rust | Python |
| LLDB | DWARF and PDB | Partial | C/C++ | Python |
| CDB | PDB | None | C/C++ | Natvis |

> IMPORTANT: CDB can be assumed to run only on Windows. No assumptions can be made about the OS
>running GDB or LLDB.

## Unsupported

Below, are several unsupported debuggers that are of particular note due to their potential impact
in the future.

* [Bugstalker](https://github.com/godzie44/BugStalker) is an x86-64 Linux debugger written in Rust,
  specifically to debug Rust programs.
  While promising, it is still in early development.
* [RAD Debugger](https://github.com/EpicGamesExt/raddebugger) is a Windows-only GUI debugger.
  It has a custom debug info format that PDB is translated into.
  The project also includes a linker that can generate their new debug info format
  during the linking phase.

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/intro.md#debuggers).
