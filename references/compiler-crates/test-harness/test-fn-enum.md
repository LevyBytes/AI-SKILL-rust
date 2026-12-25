# `test::TestFn` enum

```rust
pub enum TestFn {
    StaticTestFn(fn() -> Result<(), String>),
    StaticBenchFn(fn(&mut Bencher) -> Result<(), String>),
    StaticBenchAsTestFn(fn(&mut Bencher) -> Result<(), String>),
    DynTestFn(Arc<dyn Fn() -> Result<(), String> + Send + Sync>),
    DynBenchFn(Arc<dyn Fn(&mut Bencher) -> Result<(), String> + Send + Sync>),
    DynBenchAsTestFn(Arc<dyn Fn(&mut Bencher) -> Result<(), String> + Send + Sync>),
}
```

`test::TestFn`. Nightly-only: `test`.

## `padding`

```rust
pub fn padding(&self) -> NamePadding
```

`impl TestFn`. Nightly-only: `test`.

## Trait implementations

```rust
impl Clone for TestFn
impl Debug for TestFn
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/types.rs#L86).
