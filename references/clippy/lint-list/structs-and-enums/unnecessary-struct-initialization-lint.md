# `clippy::unnecessary_struct_initialization` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.70.0.

Message: struct built from a base that can be written mode concisely

## What it does

Checks for initialization of an identical `struct` from another instance
of the type, either by copying a base without setting any field or by
moving all fields individually.

## Why is this bad?

Readability suffers from unnecessary struct building.

## Example

```rust,no_run
struct S { s: String }

let a = S { s: String::from("Hello, world!") };
let b = S { ..a };
```

Use instead:

```rust,no_run
struct S { s: String }

let a = S { s: String::from("Hello, world!") };
let b = a;
```

The struct literal ``S { ..a }`` in the assignment to ``b`` could be replaced
with just ``a``.

## Known Problems

Has false positives when the base is a place expression that cannot be
moved out of, see [#10547](https://github.com/rust-lang/rust-clippy/issues/10547).

Empty structs are ignored by the lint.

Source: [`unnecessary_struct_initialization.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_struct_initialization.rs#L10).
