# `test::test::RunIgnored` enum

```rust
pub enum RunIgnored {
    Yes,
    No,
    Only,
}
```

`test::test::RunIgnored`, also `test::RunIgnored`. Nightly-only: `test`.

Whether ignored test should be run or not

## Variants

- **`Only`**: Run only ignored tests

## Trait implementations

```rust
impl Copy for RunIgnored
impl Clone for RunIgnored
impl Debug for RunIgnored
impl StructuralPartialEq for RunIgnored
impl PartialEq for RunIgnored
impl Eq for RunIgnored
```

Source: [`options.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/options.rs#L43).
