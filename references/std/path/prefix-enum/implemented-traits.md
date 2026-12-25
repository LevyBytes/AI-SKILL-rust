# Traits implemented by `Prefix`

## Comparison, cloning, hashing and marker traits

```rust
impl<'a> Copy for Prefix<'a>
impl<'a> Clone for Prefix<'a>
impl<'a> Hash for Prefix<'a>
impl<'a> PartialOrd for Prefix<'a>
impl<'a> Ord for Prefix<'a>
impl<'a> StructuralPartialEq for Prefix<'a>
impl<'a> PartialEq for Prefix<'a>
impl<'a> Eq for Prefix<'a>
```

## Formatting and error traits

```rust
impl<'a> Debug for Prefix<'a>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L152).
