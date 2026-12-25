# `tyvar_behind_raw_pointer` lint (warn by default)

The `tyvar_behind_raw_pointer` lint detects raw pointer to an
inference variable.

## Example

```rust,edition2015
// edition 2015
let data = std::ptr::null();
let _ = &data as *const *const ();

if data.is_null() {}
```

This will produce:

```text
warning: type annotations needed
 --> lint_example.rs:6:9
  |
6 | if data.is_null() {}
  |         ^^^^^^^
  |
  = warning: this is accepted in the current edition (Rust 2015) but is a hard error in Rust 2018!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2018/tyvar-behind-raw-pointer.html>
  = note: `#[warn(tyvar_behind_raw_pointer)]` (part of `#[warn(rust_2018_compatibility)]`) on by default
```

## Explanation

This kind of inference was previously allowed, but with the future
arrival of [arbitrary self types](https://github.com/rust-lang/rust/issues/44874), this can introduce ambiguity. To
resolve this, use an explicit type instead of relying on type
inference.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard
error in the 2018 edition. See [issue #46906](https://github.com/rust-lang/rust/issues/46906) for more details. This
is currently a hard-error on the 2018 edition, and is "warn" by
default in the 2015 edition.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#tyvar-behind-raw-pointer).
