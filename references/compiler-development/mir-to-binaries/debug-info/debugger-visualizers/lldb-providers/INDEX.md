# LLDB Python providers

- Open when the `_lldb` import fails on Windows, or `u8` values print as characters. [LLDB Python providers: Python version, limits and formats](python-setup-and-formats.md).
- Open when writing the class that wraps an `SBValue` and replaces its children. [LLDB synthetic providers and `__init__`](synthetic-providers.md).
- Open when children go stale after a step, or the return value that keeps the child cache must be chosen. [LLDB synthetic providers: `update`](update-method.md).
- Open when a container must expose elements by position and by name. [LLDB synthetic providers: `has_children`, `num_children`, `get_child_index` and `get_child_at_index`](children-methods.md).
- Open when a long or MSVC-mangled type name should be shortened, or a wrapper should act as a primitive. [LLDB synthetic providers: `get_type_name` and `get_value`](type-name-and-value.md).
- Open when the one-line text next to a variable is wrong, empty or lacks its elements. [LLDB summary providers](summary-providers.md).
- Open when `type synthetic add` patterns do not match, or the wrong formatter wins. [LLDB visualizer scripts: registration, `__lldb_init_module` and resolution order](registering-and-resolution.md).
- Open when a provider call returns invalid objects, or pointer, address and template argument helpers behave oddly. [LLDB API gotchas: `SBValue` and `SBType`](sb-value-and-sb-type.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
