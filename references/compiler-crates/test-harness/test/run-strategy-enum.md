# `test::test::RunStrategy` enum

```rust
pub enum RunStrategy {
    InProcess,
    SpawnPrimary,
}
```

`test::test::RunStrategy`. Nightly-only: `test`.

## Variants

- **`InProcess`**: Runs the test in the current process, and sends the result back over the
  supplied channel.
- **`SpawnPrimary`**: Spawns a subprocess to run the test, and sends the result back over the
  supplied channel. Requires `argv[0]` to exist and point to the binary
  that's currently running.

## Trait implementations

```rust
impl Clone for RunStrategy
impl Copy for RunStrategy
```

Source: [`options.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/options.rs#L51).
