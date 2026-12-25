# Subtyping and variance

- Open when a `&'static str` is passed where a shorter borrow is expected. [Subtyping and Variance: Subtyping](subtyping-of-lifetimes.md).
- Open when looking up the variance of `&T`, `&mut T`, `Box<T>`, `Cell<T>`, `fn(T) -> U` or raw pointers in a table. [Covariance, contravariance and invariance](covariance-contravariance-and-invariance.md).
- Open when assigning through a mutable reference could store a short-lived string in a static one. [Why `&mut T` is invariant](why-and-mut-t-is-invariant.md).
- Open when asking for the subtyping of function pointers, whose arguments are contravariant. [Why `Box`, `Cell` and `fn` have their variance](variance-of-box-cell-and-function-pointers.md).
- Open when working out the variance of a struct from the uses of its parameters. [Variance of user-defined types](variance-of-user-defined-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
