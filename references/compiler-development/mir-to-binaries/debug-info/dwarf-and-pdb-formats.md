# Debug info formats: DWARF and PDB/CodeView

## DWARF

The is the primary debug info format for `*-gnu` targets.
It is typically bundled in with the
binary, but it [can be generated as a separate file](https://gcc.gnu.org/wiki/DebugFission).
The DWARF standard is available [here](https://dwarfstd.org/).

> NOTE: To inspect DWARF debug info, [gimli](https://crates.io/crates/gimli) can be used
> programatically. If you prefer a GUI, the author recommends [DWEX](https://github.com/sevaa/dwex)

## PDB/CodeView

The primary debug info format for `*-msvc` targets.
PDB is a proprietary container format created by Microsoft that, unfortunately,
[has multiple meanings](https://docs.rs/ms-pdb/0.1.10/ms_pdb/taster/enum.Flavor.html).
We are concerned with ordinary PDB files, as Portable PDB is used mainly for .Net applications.
PDB files are separate from the compiled binary and use the `.pdb` extension.

PDB files contain CodeView objects, equivalent to DWARF's tags.
CodeView, the debugger that consumed CodeView objects, was originally released in 1985.
Its original intent was for C debugging,
and was later extended to support Visual C++.
There are still minor alterations to the format to support modern architectures and languages,
but many of these changes are undocumented and/or sparsely used.

It is important to keep this context in mind when working with CodeView objects.
Due to its origins,
the "feature-set" of these objects is very limited, and focused around the core features of C.
It does not have many of the convenience or features of modern DWARF standards.
A fair number of workarounds exist within the debug info stack
to compensate for CodeView's shortcomings.

Due to its proprietary nature, it is very difficult to find information about PDB and CodeView.
Many of the sources were made at vastly different times
and contain incomplete or somewhat contradictory information.
As such, this page will aim to collect as many sources as possible.

* [TIS PE specification](https://web.archive.org/web/20260315080740/http://x-ways.net/winhex/kb/ff/PE_EXE.pdf)
which includes a lengthy section titled "Microsoft Symbol and Type Information", detailing much of
the CodeView format.
The document was created in 1993, but the information is still detailed,
accurate, and has useful diagrams.
* LLVM
    * [CodeView Overview](https://llvm.org/docs/SourceLevelDebugging.html#codeview-debug-info-format)
    * [PDB Overview and technical details](https://llvm.org/docs/PDB/index.html)
* Microsoft
    * [microsoft-pdb](https://github.com/microsoft/microsoft-pdb) - A C/C++ implementation of a PDB
    reader.
    The implementation does not contain the full PDB or CodeView specification, but does
    contain enough information for other PDB consumers to be written.
    At time of writing (Nov 2025),
    this repo has been archived for several years.
    * [pdb-rs](https://github.com/microsoft/pdb-rs/) - A Rust-based PDB reader and writer based on
    other publicly-available information.
    Does not guarantee stability or spec compliance.
    Also contains `pdbtool`, which can dump PDB files (`cargo install --locked pdbtool`)
    * [Debug Interface Access SDK](https://learn.microsoft.com/en-us/visualstudio/debugger/debug-interface-access/getting-started-debug-interface-access-sdk).
    While it does not document the PDB format directly, details can be gleaned from the interface
    itself.
    * [PDB-Documentation](https://github.com/PascalBeyer/PDB-Documentation) - a resource compiling
    much of the publicly available information about PDB and CodeView.

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/intro.md#dwarf).
