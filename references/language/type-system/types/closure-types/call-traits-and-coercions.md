# Call traits and coercions: `Fn`, `FnMut`, `FnOnce` and `fn` pointers

r[type.closure.call]

r[type.closure.call.intro]
Closure types all implement [`FnOnce`](../../../../core/ops/closure-traits/fn-once-trait.md), indicating that they can be called once by consuming ownership of the closure. Additionally, some closures implement more specific call traits:

r[type.closure.call.fn-mut]

* A closure which does not move out of any captured variables implements [`FnMut`](../../../../core/ops/closure-traits/fn-mut-trait.md), indicating that it can be called by mutable reference.

r[type.closure.call.fn]

* A closure which does not mutate or move out of any captured variables implements [`Fn`](../../../../core/ops/closure-traits/fn-trait.md), indicating that it can be called by shared reference.

> [!NOTE]
> `move` closures may still implement [`Fn`](../../../../core/ops/closure-traits/fn-trait.md) or [`FnMut`](../../../../core/ops/closure-traits/fn-mut-trait.md), even though they capture variables by move. This is because the traits implemented by a closure type are determined by what the closure does with captured values, not how it captures them.

r[type.closure.non-capturing]
*Non-capturing closures* are closures that don't capture anything from their environment. Non-async, non-capturing closures can be coerced to function pointers (e.g., `fn()`) with the matching signature.

```rust
let add = |x, y| x + y;

let mut x = add(5,7);

type Binop = fn(i32, i32) -> i32;
let bo: Binop = add;
x = bo(5,7);
```

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#call-traits-and-coercions).
