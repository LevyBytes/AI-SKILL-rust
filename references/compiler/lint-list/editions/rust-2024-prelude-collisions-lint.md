# `rust_2024_prelude_collisions` lint (allowed by default)

The `rust_2024_prelude_collisions` lint detects the usage of trait methods which are ambiguous
with traits added to the prelude in future editions.

## Example

```rust,edition2021,compile_fail
#![deny(rust_2024_prelude_collisions)]
trait Meow {
    fn poll(&self) {}
}
impl<T> Meow for T {}

fn main() {
    core::pin::pin!(async {}).poll();
    //                        ^^^^^^
    // This call to try_into matches both Future::poll and Meow::poll as
    // `Future` has been added to the Rust prelude in 2024 edition.
}
```

This will produce:

```text
error: trait method `poll` will become ambiguous in Rust 2024
 --> lint_example.rs:8:5
  |
8 |     core::pin::pin!(async {}).poll();
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ help: disambiguate the associated function: `Meow::poll(&core::pin::pin!(async {}))`
  |
  = warning: this is accepted in the current edition (Rust 2021) but is a hard error in Rust 2024!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/prelude.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(rust_2024_prelude_collisions)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Rust 2024, introduces two new additions to the standard library's prelude:
`Future` and `IntoFuture`. This results in an ambiguity as to which method/function
to call when an existing `poll`/`into_future` method is called via dot-call syntax or
a `poll`/`into_future` associated function is called directly on a type.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#rust-2024-prelude-collisions).
