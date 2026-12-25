# `test::OutputFormat` enum

```rust
pub enum OutputFormat {
    Pretty,
    Terse,
    Json,
    Junit,
}
```

`test::OutputFormat`. Nightly-only: `test`.

Format of the test results output

## Variants

- **`Pretty`**: Verbose output
- **`Terse`**: Quiet output
- **`Json`**: JSON output
- **`Junit`**: JUnit output

## Trait implementations

```rust
impl Copy for OutputFormat
impl Clone for OutputFormat
impl Debug for OutputFormat
impl Default for OutputFormat
impl StructuralPartialEq for OutputFormat
impl PartialEq for OutputFormat
impl Eq for OutputFormat
```

Source: [`options.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/options.rs#L29).
