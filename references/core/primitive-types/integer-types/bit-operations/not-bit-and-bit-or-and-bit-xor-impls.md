# Integer types: `Not`, `BitAnd`, `BitOr`, `BitXor` and their assigning forms

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
impl BitXorAssign<i64> for Saturating<i64>
impl BitXorAssign<&i64> for Saturating<i64>
impl BitXorAssign<i64> for Wrapping<i64>
impl BitXorAssign<&i64> for Wrapping<i64>
impl BitXor for i64
impl BitXor<i64> for &i64
impl BitXor<&i64> for i64
impl BitXor<&i64> for &i64
impl BitXorAssign for i64
impl BitXorAssign<&i64> for i64
impl BitOrAssign<i64> for Saturating<i64>
impl BitOrAssign<&i64> for Saturating<i64>
impl BitOrAssign<i64> for Wrapping<i64>
impl BitOrAssign<&i64> for Wrapping<i64>
impl BitOr for i64
impl BitOr<i64> for &i64
impl BitOr<&i64> for i64
impl BitOr<&i64> for &i64
impl BitOrAssign for i64
impl BitOrAssign<&i64> for i64
impl BitAndAssign<i64> for Saturating<i64>
impl BitAndAssign<&i64> for Saturating<i64>
impl BitAndAssign<i64> for Wrapping<i64>
impl BitAndAssign<&i64> for Wrapping<i64>
impl BitAnd for i64
impl BitAnd<i64> for &i64
impl BitAnd<&i64> for i64
impl BitAnd<&i64> for &i64
impl BitAndAssign for i64
impl BitAndAssign<&i64> for i64
impl Not for i64
impl Not for &i64
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397).
