# `clippy::missing_enforced_import_renames` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.55.0.

Message: enforce import renames

## What it does

Checks for imports that do not rename the item as specified
in the `enforced-import-renames` config option.

Note: Even though this lint is warn-by-default, it will only trigger if
import renames are defined in the `clippy.toml` file.

## Why is this bad?

Consistency is important; if a project has defined import renames, then they should be
followed. More practically, some item names are too vague outside of their defining scope,
in which case this can enforce a more meaningful naming.

## Example

An example clippy.toml configuration:

```toml
# clippy.toml
enforced-import-renames = [
    { path = "serde_json::Value", rename = "JsonValue" },
]
```

```rust,ignore
use serde_json::Value;
```

Use instead:

```rust,ignore
use serde_json::Value as JsonValue;
```

## Configuration

- [`enforced-import-renames`](../../configuration/lint-configuration/paths-and-imports/enforced-import-renames.md#enforced-import-renames): The list of imports to always rename, a fully qualified path followed by the rename. (default: `[]`)

Source: [`missing_enforced_import_rename.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/missing_enforced_import_rename.rs#L13).
