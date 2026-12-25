# Coercions: sites, one-to-one coercions and adjustments

## Coercions

Coercions are implicit operations which transform a value into a different type.
A coercion *site* is a position where a coercion is able to be implicitly performed.
There are two kinds of coercion sites:

- one-to-one
- LUB (Least-Upper-Bound)

```rust
let one_to_one_coercion: &u32 = &mut 8;

let lub_coercion = match my_bool {
    true => &mut 10,
    false => &12,
};
```

See the Reference page on coercions for descriptions of what coercions exist and what expressions are coercion sites: <https://doc.rust-lang.org/reference/type-coercions.html>

## one-to-one coercions

With a one-to-one coercion, we coerce from one singular type to a known target type.
In the above example this would be the coercion from `&mut u32` to `&u32`.

A one-to-one coercion can be performed by calling [`FnCtxt::coerce`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_hir_typeck/fn_ctxt/struct.FnCtxt.html#method.coerce).

## Implementation nuances: Adjustments

When a coerce operation succeeds we record what kind of coercion it was, for example an unsize coercion or an autoderef etc. This is handled as part of the coerce operation by writing a list of *adjustments* into the in-progress [`TypeckResults`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/struct.TypeckResults.html).

When building THIR,
we take the adjustments stored in the `TypeckResults` and make all of the coercion steps explicit.
After this point in the compiler,
there isn't really a notion of coercions, only explicit casts and subtyping in the MIR.

TODO: write and link to an adjustments chapter here

Source: [`coercions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/hir-typeck/coercions.md).
