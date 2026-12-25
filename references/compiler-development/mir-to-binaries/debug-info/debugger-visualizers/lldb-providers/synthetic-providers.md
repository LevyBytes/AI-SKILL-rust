# LLDB synthetic providers and `__init__`

## Synthetic Providers

The official documentation is [here](https://lldb.llvm.org/use/variable.html#synthetic-children),
but some information is vague, outdated, or entirely missing.

Nearly all interaction the user has with variables will be through LLDB's
[`SBValue` objects](https://lldb.llvm.org/python_api/lldb.SBValue.html) which are used both in the Python API, and internally via LLDB's
plugins and CLI.

A Synthetic Provider is a Python class, written with a specific interface, that is associated with
one or more Rust types.
The Synthetic Provider wraps `SBValue` objects and LLDB will call our
class's functions when inspecting the variable.

The wrapped value is still an `SBValue`, but when calling e.g. `SBValue.GetChildAtIndex`, it will
internally call `SyntheticProvider.get_child_at_index`.
You can check if a value has a synthetic
provider via `SBValue.IsSynthetic()`, and which synthetic it is via `SBValue.GetTypeSynthetic()`.
If you want to interact with the underlying non-synthetic value, you can call
`SBValue.GetNonSyntheticValue()`.

The expected interface is as follows:

```python
class SyntheticProvider:
    def __init__(self, valobj: SBValue, _lldb_internal): ...

    # optional
    def update(self) -> bool: ...

    # optional
    def has_children(self) -> bool: ...

    # optional
    def num_children(self, max_children: int) -> int: ...

    def get_child_index(self, name: str) -> int: ...

    def get_child_at_index(self, index: int) -> SBValue: ...

    # optional
    def get_type_name(self) -> str: ...

    # optional
    def get_value(self) -> SBValue: ...
```

Below are explanations of the methods, their quirks, and how they should generally be used.
If a method overrides an `SBValue` method, that method will be listed.

## `__init__`

This function is called once per object, and must store the `valobj` in the Python class so that it
is accessible elsewhere.
Very little else should be done here.

Source: [`lldb-visualizers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-visualizers.md#synthetic-providers).
