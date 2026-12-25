# Ownership and Lifetimes

- Open when seeing the use-after-free bugs that ownership and borrowing prevent. [Ownership and Lifetimes: why Rust tracks them](ownership-and-lifetimes.md).
- Open when asking when two pointers may overlap and which optimizations depend on it. [References and aliasing](aliasing/INDEX.md).
- Open when the borrow checker rejects code, a lifetime is unbounded, or a closure bound needs `for<'a>`. [Lifetimes](lifetimes/INDEX.md).
- Open when asking whether a longer lifetime may be used in place of a shorter one inside a type. [Subtyping and variance](variance/INDEX.md).
- Open when a destructor makes a borrow fail with `does not live long enough`, or `#[may_dangle]` is considered. [Drop check](drop-check/INDEX.md).
- Open when a type has an unused lifetime or type parameter, or must act as if it owned `T`. [`PhantomData`](phantom-data/INDEX.md).
- Open when several parts of one value must be borrowed mutably at the same time. [Splitting borrows](splitting-borrows/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
