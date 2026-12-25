# LLDB visualizer scripts: registration, `__lldb_init_module` and resolution order

## Writing visualizer scripts

> IMPORTANT: Unlike GDB and CDB, LLDB can debug executables with either DWARF or PDB debug info.
>Visualizers must be written to account for both formats whenever possible. See:
>[rust-codegen](../../rust-codegen/type-descriptions-and-quirks.md#dwarf-vs-pdb) for an overview of the differences

Scripts are injected into LLDB via the CLI command `command script import <path-to-script>.py`.
Once
injected, classes and functions can be added to the synthetic/summary pool with `type synthetic add`
and `type summary add` respectively.
The summaries and synthetics can be associated with a
"category", which is typically named after the language the providers are intended for.
The category we use will be called `Rust`.

> TIP: all LLDB commands can be prefixed with `help` (e.g. `help type synthetic add`) for a brief
description, list of arguments, and examples.

In the past, we used `command source ...`, which executes a series of CLI commands from the
file `lldb_commands` to add providers.
This file was somewhat unwieldy,
and has been supplanted by the Python API equivalent outlined below.

## `__lldb_init_module`

This is an optional function of the form:

```python
def __lldb_init_module(debugger: SBDebugger, _lldb_internal) -> None: ...
```

This function is called at the end of `command script import ...`, but before control returns back
to the CLI.
It allows the script to initialize its own state.

Crucially, it is passed a reference to the debugger itself.
This allows us to create the `Rust` category and add providers to it.
It can also allow us to conditionally change which providers we
use depending on what version of LLDB the script detects.
This is vital for backwards compatibility
once we begin using recognizer functions, as recognizers were added in lldb 19.0.

## Visualizer resolution

The order that visualizers resolve in is listed [here](https://lldb.llvm.org/use/variable.html#finding-formatters-101).
In short:

* If there is an exact match (non-regex name, recognizer function, or type already matched to
provider), use that
* If the object is a pointer/reference, try to use the dereferenced type's formatter
* If the object is a typedef, check the underlying type for a formatter
* If none of the above work, iterate through the regex type matchers

Within each of those steps, **iteration is done backwards** to allow new commands to "override" old
commands.
This is important for cases like `Box<str>` vs `Box<T>`, were we want a specialized
synthetic for the former, but a more generalized synthetic for the latter.

Source: [`lldb-visualizers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-visualizers.md#writing-visualizer-scripts).
