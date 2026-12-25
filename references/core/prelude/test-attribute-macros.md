# `#[test]`, `#[bench]` and `#[test_case]` macros

## `bench!`

```rust
#[bench]
```

`core::prelude::v1::bench`. Nightly-only: `test`.

Attribute macro applied to a function to turn it into a benchmark test.

## `test!`

```rust
#[test]
```

`core::prelude::v1::test`. Stable since 1.0.0.

Attribute macro applied to a function to turn it into a unit test.

See [the reference](../../language/attributes/testing/the-test-attribute.md#the-test-attribute) for more info.

## `test_case!`

```rust
#[test_case]
```

`core::prelude::v1::test_case`. Nightly-only: `custom_test_frameworks`.

An implementation detail of the `#[test]` and `#[bench]` macros.

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1813).
