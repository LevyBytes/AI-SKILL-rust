# `test::TestType` enum

```rust
pub enum TestType {
    UnitTest,
    IntegrationTest,
    DocTest,
    Unknown,
}
```

`test::TestType`. Nightly-only: `test`.

Type of the test according to the [Rust book](../../cargo/cargo-guide/tests.md)
conventions.

## Variants

- **`UnitTest`**: Unit-tests are expected to be in the `src` folder of the crate.
- **`IntegrationTest`**: Integration-style tests are expected to be in the `tests` folder of the crate.
- **`DocTest`**: Doctests are created by the `librustdoc` manually, so it's a different type of test.
- **`Unknown`**: Tests for the sources that don't follow the project layout convention
  (e.g. tests in raw `main.rs` compiled by calling `rustc --test` directly).

## Trait implementations

```rust
impl Copy for TestType
impl Clone for TestType
impl Debug for TestType
impl StructuralPartialEq for TestType
impl PartialEq for TestType
impl Eq for TestType
impl Hash for TestType
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/types.rs#L19).
