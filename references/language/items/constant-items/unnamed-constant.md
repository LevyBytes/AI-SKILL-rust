# Unnamed constant: `const _`

r[items.const.unnamed]

r[items.const.unnamed.intro]
Unlike an [associated constant](../associated-items/associated-constants.md#associated-constants), a [free](../../appendices/glossary/names-items-crates-and-modules.md#free-item) constant may be unnamed by using an underscore instead of the name. For example:

```rust
const _: () =  { struct _SameNameTwice; };

// OK although it is the same name as above:
const _: () =  { struct _SameNameTwice; };
```

r[items.const.unnamed.repetition]
As with [underscore imports](../use-declarations/as-renames-and-underscore-imports.md#underscore-imports), macros may safely emit the same unnamed constant in the same scope more than once. For example, the following should not produce an error:

```rust
macro_rules! m {
    ($item: item) => { $item $item }
}

m!(const _: () = (););
// This expands to:
// const _: () = ();
// const _: () = ();
```

Source: [`constant-items`](https://doc.rust-lang.org/1.100.1/reference/items/constant-items.html#unnamed-constant).
