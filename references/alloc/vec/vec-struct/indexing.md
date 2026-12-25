# `Vec`: indexing with `v[i]` and when it panics

## Indexing

The `Vec` type allows access to values by index, because it implements the
[`Index`](../../../core/ops/index-trait.md) trait. An example will be more explicit:

```rust
let v = vec![0, 2, 4, 6];
println!("{}", v[1]); // it will display '2'
```

However be careful: if you try to access an index which isn't in the `Vec`,
your software will panic! You cannot do this:

```rust,should_panic
let v = vec![0, 2, 4, 6];
println!("{}", v[6]); // it will panic!
```

Use [`get`](../../../core/primitive-types/slice-type/element-access/get-and-get-mut.md) and [`get_mut`](../../../core/primitive-types/slice-type/element-access/get-and-get-mut.md) if you want to check whether the index is in
the `Vec`.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L442).
