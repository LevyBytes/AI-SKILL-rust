# Constant operators, borrows with extended scope, loops and matches

## Constant expressions

r[const-eval.const-expr.builtin-arith-logic]

* Built-in [negation](../statements-and-expressions/expressions/operator-expressions/negation-operators.md), [arithmetic](../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md#arithmetic-and-logical-binary-operators), [logical](../statements-and-expressions/expressions/operator-expressions/arithmetic-and-logical-binary-operators.md#arithmetic-and-logical-binary-operators), [comparison](../statements-and-expressions/expressions/operator-expressions/comparison-operators.md#comparison-operators) or [lazy boolean](../statements-and-expressions/expressions/operator-expressions/lazy-boolean-operators.md#lazy-boolean-operators) operators used on integer and floating point types, `bool`, and `char`.

r[const-eval.const-expr.borrows]

* All forms of [borrow](../statements-and-expressions/expressions/operator-expressions/borrow-operators.md)s, including raw borrows, except borrows of expressions whose temporary scopes would be extended (see [temporary lifetime extension](../type-system/destructors/temporary-lifetime-extension-and-promotion.md)) to the end of the program and which are either:

* Mutable borrows.
* Shared borrows of expressions that result in values with [interior mutability](../type-system/interior-mutability.md).

```rust,compile_fail,E0764
// Due to being in tail position, this borrow extends the scope of the
// temporary to the end of the program. Since the borrow is mutable,
// this is not allowed in a const expression.
const C: &u8 = &mut 0; // ERROR not allowed
```

```rust,compile_fail,E0764
// Const blocks are similar to initializers of `const` items.
let _: &u8 = const { &mut 0 }; // ERROR not allowed
```

```rust,compile_fail,E0492
# use core::sync::atomic::AtomicU8;
// This is not allowed as 1) the temporary scope is extended to the
// end of the program and 2) the temporary has interior mutability.
const C: &AtomicU8 = &AtomicU8::new(0); // ERROR not allowed
```

```rust,compile_fail,E0492
# use core::sync::atomic::AtomicU8;
// As above.
let _: &_ = const { &AtomicU8::new(0) }; // ERROR not allowed
```

```rust
# #![allow(static_mut_refs)]
// Even though this borrow is mutable, it's not of a temporary, so
// this is allowed.
const C: &u8 = unsafe { static mut S: u8 = 0; &mut S }; // OK
```

```rust
# use core::sync::atomic::AtomicU8;
// Even though this borrow is of a value with interior mutability,
// it's not of a temporary, so this is allowed.
const C: &AtomicU8 = {
    static S: AtomicU8 = AtomicU8::new(0); &S // OK
};
```

```rust
# use core::sync::atomic::AtomicU8;
// This shared borrow of an interior mutable temporary is allowed
// because its scope is not extended.
const C: () = { _ = &AtomicU8::new(0); }; // OK
```

```rust
// Even though the borrow is mutable and the temporary lives to the
// end of the program due to promotion, this is allowed because the
// borrow is not in tail position and so the scope of the temporary
// is not extended via temporary lifetime extension.
const C: () = { let _: &'static mut [u8] = &mut []; }; // OK
//                                              ~~
//                                     Promoted temporary.
```

r[const-eval.const-expr.loop]

* [loop](../statements-and-expressions/expressions/loop-expressions/loops-and-infinite-loops.md#infinite-loops) and [while](../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md#predicate-loops) expressions.

r[const-eval.const-expr.if-match]

* [if](../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md) and [match](../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) expressions.

Source: [`const_eval`](https://doc.rust-lang.org/1.100.1/reference/const_eval.html#constant-expressions).
