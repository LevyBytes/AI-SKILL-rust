# `std::mem::offset_of`: layout is subject to change

## Layout is subject to change

Note that type layout is, in general, [subject to change and
platform-specific](../../language/type-system/type-layout/size-and-alignment.md). If
layout stability is required, consider using an [explicit `repr` attribute](../../language/type-system/type-layout/representations.md).

Rust guarantees that the offset of a given field within a given type will not
change over the lifetime of the program. However, two different compilations of
the same program may result in different layouts. Also, even within a single
program execution, no guarantees are made about types which are *similar* but
not *identical*, e.g.:

```rust
struct Wrapper<T, U>(T, U);

type A = Wrapper<u8, u8>;
type B = Wrapper<u8, i8>;

// Not necessarily identical even though `u8` and `i8` have the same layout!
// assert_eq!(mem::offset_of!(A, 1), mem::offset_of!(B, 1));

#[repr(transparent)]
struct U8(u8);

type C = Wrapper<u8, U8>;

// Not necessarily identical even though `u8` and `U8` have the same layout!
// assert_eq!(mem::offset_of!(A, 1), mem::offset_of!(C, 1));

struct Empty<T>(core::marker::PhantomData<T>);

// Not necessarily identical even though `PhantomData` always has the same layout!
// assert_eq!(mem::offset_of!(Empty<u8>, 0), mem::offset_of!(Empty<i8>, 0));
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1669).
