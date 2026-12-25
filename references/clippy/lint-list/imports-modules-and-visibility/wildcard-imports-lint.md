# `clippy::wildcard_imports` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.43.0.

Message: lint `use _::*` statements

## What it does

Checks for wildcard imports `use _::*`.

## Why is this bad?

wildcard imports can pollute the namespace. This is especially bad if
you try to import something through a wildcard, that already has been imported by name from
a different source:

```rust,ignore
use crate1::foo; // Imports a function named foo
use crate2::*; // Has a function named foo

foo(); // Calls crate1::foo
```

This can lead to confusing error messages at best and to unexpected behavior at worst.

## Exceptions

Wildcard imports are allowed from modules that their name contains `prelude`. Many crates
(including the standard library) provide modules named "prelude" specifically designed
for wildcard import.

Wildcard imports reexported through `pub use` are also allowed.

`use super::*` is allowed in test modules. This is defined as any module with "test" in the name.

These exceptions can be disabled using the `warn-on-all-wildcard-imports` configuration flag.

## Known problems

If macros are imported through the wildcard, this macro is not included
by the suggestion and has to be added by hand.

Applying the suggestion when explicit imports of the things imported with a glob import
exist, may result in `unused_imports` warnings.

## Example

```rust,ignore
use crate1::*;

foo();
```

Use instead:

```rust,ignore
use crate1::foo;

foo();
```

## Configuration

- [`allowed-wildcard-imports`](../../configuration/lint-configuration/paths-and-imports/wildcard-imports.md#allowed-wildcard-imports): List of path segments allowed to have wildcard imports. (default: `[]`)
- [`warn-on-all-wildcard-imports`](../../configuration/lint-configuration/paths-and-imports/wildcard-imports.md#warn-on-all-wildcard-imports): Whether to emit warnings on all wildcard imports, including those from `prelude`, from `super` in tests, or for `pub use` reexports. (default: `false`)

Source: [`wildcard_imports.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/wildcard_imports.rs#L48).
