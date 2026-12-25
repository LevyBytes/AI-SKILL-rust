# `core::panicking::panic_const` module: panics for failed compiler checks

- Open when a backtrace or binary contains a `panic_const_*_overflow` symbol. [`panic_const`: overflow panics for add, sub, mul, div, rem, neg, shl and shr](arithmetic-overflow.md).
- Open when a backtrace ends in a division or remainder whose divisor was 0. [`panic_const`: `panic_const_div_by_zero` and `panic_const_rem_by_zero`](division-by-zero.md).
- Open when a coroutine, async function or generator was resumed again after it had completed. [`panic_const`: the `*_resumed` functions and `panic_const_gen_fn_none`](resumed-coroutines.md).
- Open when a coroutine, async function or generator was resumed again after it had panicked. [`panic_const`: the `*_resumed_panic` functions and `panic_const_gen_fn_none_panic`](resumed-panic-coroutines.md).
- Open when a coroutine, async function or generator was resumed again after its async drop. [`panic_const`: the `*_resumed_drop` functions and `panic_const_gen_fn_none_drop`](resumed-drop-coroutines.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
