# `clippy::disallowed_macros` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.66.0.

Message: use of a disallowed macro

## What it does

Denies the configured macros in clippy.toml

Note: Even though this lint is warn-by-default, it will only trigger if
macros are defined in the clippy.toml file.

## Why is this bad?

Some macros are undesirable in certain contexts, and it's beneficial to
lint for them as needed.

## Example

An example clippy.toml configuration:

```toml
# clippy.toml
disallowed-macros = [
    # Can use a string as the path of the disallowed macro.
    "std::print",
    # Can also use an inline table with a `path` key.
    { path = "std::println" },
    # When using an inline table, can add a `reason` for why the macro
    # is disallowed.
    { path = "serde::Serialize", reason = "no serializing" },
    # This would normally error if the path is incorrect, but with `allow-invalid` = `true`,
    # it will be silently ignored
    { path = "std::invalid_macro", reason = "use alternative instead", allow-invalid = true }
]
```

```rust,no_run
use serde::Serialize;

println!("warns");

// The diagnostic will contain the message "no serializing"
#[derive(Serialize)]
struct Data {
    name: String,
    value: usize,
}
```

## Configuration

- [`disallowed-macros`](../../configuration/lint-configuration/disallowed-methods-types-macros-and-fields.md#disallowed-macros): The list of disallowed macros, written as fully qualified paths. (default: `[]`)

Source: [`disallowed_macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/disallowed_macros.rs#L19).
