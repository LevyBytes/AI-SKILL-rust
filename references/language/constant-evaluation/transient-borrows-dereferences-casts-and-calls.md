# Constant borrows: transient, indirect and static places, with dereferences, casts and calls

> [!NOTE]
> In other words --- to focus on what's allowed rather than what's not allowed --- shared borrows of interior mutable data and mutable borrows are only allowed in a [const context](const-context.md) when the borrowed [place expression](../statements-and-expressions/expressions/place-and-value-expressions.md) is *transient*, *indirect*, or *static*.
>
> A place expression is *transient* if it is a variable local to the current const context or an expression whose temporary scope is contained inside the current const context.
>
> ```rust
> // The borrow is of a variable local to the initializer, therefore
> // this place expression is transient.
> const C: () = { let mut x = 0; _ = &mut x; };
> ```
>
> ```rust
> // The borrow is of a temporary whose scope has not been extended,
> // therefore this place expression is transient.
> const C: () = { _ = &mut 0u8; };
> ```
>
> ```rust
> // When a temporary is promoted but not lifetime extended, its
> // place expression is still treated as transient.
> const C: () = { let _: &'static mut [u8] = &mut []; };
> ```
>
> A place expression is *indirect* if it is a [dereference expression](../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md).
>
> ```rust
> const C: () = { _ = &mut *(&mut 0); };
> ```
>
> A place expression is *static* if it is a `static` item.
>
> ```rust
> # #![allow(static_mut_refs)]
> const C: &u8 = unsafe { static mut S: u8 = 0; &mut S };
> ```

> [!NOTE]
> One surprising consequence of these rules is that we allow this,
>
> ```rust
> const C: &[u8] = { let x: &mut [u8] = &mut []; x }; // OK
> //                                    ~~~~~~~
> // Empty arrays are promoted even behind mutable borrows.
> ```
>
> but we disallow this similar code:
>
> ```rust,compile_fail,E0764
> const C: &[u8] = &mut []; // ERROR
> //               ~~~~~~~
> //           Tail expression.
> ```
>
> The difference between these is that, in the first, the empty array is [promoted](../type-system/destructors/temporary-lifetime-extension-and-promotion.md#constant-promotion) but its scope does not undergo [temporary lifetime extension](../type-system/destructors/temporary-lifetime-extension-and-promotion.md), so we consider the [place expression](../statements-and-expressions/expressions/place-and-value-expressions.md) to be transient (even though after promotion the place indeed lives to the end of the program). In the second, the scope of the empty array temporary does undergo lifetime extension, and so it is rejected due to being a mutable borrow of a lifetime-extended temporary (and therefore borrowing a non-transient place expression).
>
> The effect is surprising because temporary lifetime extension, in this case, causes less code to compile than would without it.
>
> See [issue #143129](https://github.com/rust-lang/rust/issues/143129) for more details.

r[const-eval.const-expr.deref]

* [Dereference expressions](../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md).

  ```rust,no_run
  # use core::cell::UnsafeCell;
  const _: u8 = unsafe {
      let x: *mut u8 = &raw mut *&mut 0;
      //                        ^^^^^^^
      //             Dereference of mutable reference.
      *x = 1; // Dereference of mutable pointer.
      *(x as *const u8) // Dereference of constant pointer.
  };
  const _: u8 = unsafe {
      let x = &UnsafeCell::new(0);
      *x.get() = 1; // Mutation of interior mutable value.
      *x.get()
  };
  ```

r[const-eval.const-expr.group]

* [Grouped](../statements-and-expressions/expressions/grouped-expressions.md) expressions.

r[const-eval.const-expr.cast]

* [Cast](../statements-and-expressions/expressions/operator-expressions/casts/type-cast-expressions.md) expressions, except
  * pointer to address casts and
  * function pointer to address casts.

r[const-eval.const-expr.const-fn]

* Calls of [const functions](../items/functions/functions.md#const-functions) and const methods.

Source: [`const_eval`](https://doc.rust-lang.org/1.100.1/reference/const_eval.html#constant-expressions).
