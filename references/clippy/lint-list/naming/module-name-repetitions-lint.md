# `clippy::module_name_repetitions` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.33.0.

Message: type names prefixed/postfixed with their containing module's name

## What it does

Detects public item names that are prefixed or suffixed by the
containing public module's name.

## Why is this bad?

It requires the user to type the module name twice in each usage,
especially if they choose to import the module rather than its contents.

Lack of such repetition is also the style used in the Rust standard library;
e.g. `io::Error` and `fmt::Error` rather than `io::IoError` and `fmt::FmtError`;
and `array::from_ref` rather than `array::array_from_ref`.

## Known issues

Glob re-exports are ignored; e.g. this will not warn even though it should:

```rust,no_run
pub mod foo {
    mod iteration {
        pub struct FooIter {}
    }
    pub use iteration::*; // creates the path `foo::FooIter`
}
```

## Example

```rust,no_run
mod cake {
    struct BlackForestCake;
}
```

Use instead:

```rust,no_run
mod cake {
    struct BlackForest;
}
```

## Past names

- `clippy::stutter`

## Configuration

- [`allow-exact-repetitions`](../../configuration/lint-configuration/naming/repeated-prefixes-in-names.md#allow-exact-repetitions): Whether an item should be allowed to have the same name as its containing module (default: `true`)
- [`allowed-prefixes`](../../configuration/lint-configuration/naming/repeated-prefixes-in-names.md#allowed-prefixes): List of prefixes to allow when determining whether an item's name ends with the module's name. If the rest of an item's name is an allowed prefix (e.g. item `ToFoo` or `to_foo` in module `foo`), then don't emit a warning. (default: `["to", "as", "into", "from", "try_into", "try_from"]`)

Source: [`item_name_repetitions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/item_name_repetitions.rs#L78).
