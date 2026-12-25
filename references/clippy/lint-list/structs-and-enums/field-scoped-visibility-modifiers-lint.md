# `clippy::field_scoped_visibility_modifiers` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.81.0.

Message: checks for usage of a scoped visibility modifier, like `pub(crate)`, on fields

## What it does

Checks for usage of scoped visibility modifiers, like `pub(crate)`, on fields. These
make a field visible within a scope between public and private.

## Why restrict this?

Scoped visibility modifiers cause a field to be accessible within some scope between
public and private, potentially within an entire crate. This allows for fields to be
non-private while upholding internal invariants, but can be a code smell. Scoped visibility
requires checking a greater area, potentially an entire crate, to verify that an invariant
is upheld, and global analysis requires a lot of effort.

## Example

```rust,no_run
pub mod public_module {
    struct MyStruct {
        pub(crate) first_field: bool,
        pub(super) second_field: bool
    }
}
```

Use instead:

```rust,no_run
pub mod public_module {
    struct MyStruct {
        first_field: bool,
        second_field: bool
    }
    impl MyStruct {
        pub(crate) fn get_first_field(&self) -> bool {
            self.first_field
        }
        pub(super) fn get_second_field(&self) -> bool {
            self.second_field
        }
    }
}
```

Source: [`field_scoped_visibility_modifiers.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/field_scoped_visibility_modifiers.rs#L5).
