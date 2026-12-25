# `clippy::struct_excessive_bools` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.43.0.

Message: using too many bools in a struct

## What it does

Checks for excessive
use of bools in structs.

## Why is this bad?

Excessive bools in a struct is often a sign that
the type is being used to represent a state
machine, which is much better implemented as an
enum.

The reason an enum is better for state machines
over structs is that enums more easily forbid
invalid states.

Structs with too many booleans may benefit from refactoring
into multi variant enums for better readability and API.

## Example

```rust,no_run
struct S {
    is_pending: bool,
    is_processing: bool,
    is_finished: bool,
}
```

Use instead:

```rust,no_run
enum S {
    Pending,
    Processing,
    Finished,
}
```

## Configuration

- [`max-struct-bools`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#max-struct-bools): The maximum number of bool fields a struct can have (default: `3`)

Source: [`excessive_bools.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/excessive_bools.rs#L65).
