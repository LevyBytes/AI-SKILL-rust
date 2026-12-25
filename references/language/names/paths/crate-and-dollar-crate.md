# Path qualifiers: `crate` and `$crate`

## `crate`

r[paths.qualifiers.crate]

r[paths.qualifiers.crate.intro]
`crate` resolves the path relative to the current crate.

r[paths.qualifiers.crate.allowed-positions]
`crate` can only be used as the first segment, without a preceding `::`.

```rust
fn foo() {}
mod a {
    fn bar() {
        crate::foo();
    }
}
# fn main() {}
```

## `$crate`

r[paths.qualifiers.macro-crate]

r[paths.qualifiers.macro-crate.allowed-positions]
[`$crate`](../../macros/hygiene.md) is only used within [macro transcribers](../../macros/macros-and-macro-rules-syntax.md), and can only be used as the first segment, without a preceding `::`.

r[paths.qualifiers.macro-crate.hygiene]
[`$crate`](../../macros/hygiene.md) will expand to a path to access items from the top level of the crate where the macro is defined, regardless of which crate the macro is invoked.

```rust
pub fn increment(x: u32) -> u32 {
    x + 1
}

#[macro_export]
macro_rules! inc {
    ($x:expr) => ( $crate::increment($x) )
}
# fn main() { }
```

Source: [`paths`](https://doc.rust-lang.org/1.100.1/reference/paths.html#crate).
