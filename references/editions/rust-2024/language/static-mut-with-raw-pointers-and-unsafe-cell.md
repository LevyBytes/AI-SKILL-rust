# Alternatives to `static mut`: raw pointers, `UnsafeCell` with `Sync` and safe references

## Raw pointers

In some cases you can continue to use `static mut`, but avoid creating references. For example, if you just need to pass [raw pointers](../../../language/type-system/types/pointer-types.md#raw-pointers-const-and-mut) into a C library, don't create an intermediate reference. Instead you can use [raw borrow operators](../../../language/statements-and-expressions/expressions/operator-expressions/raw-borrow-operators.md), like in the following example:

```rust,edition2024,no_run
# #[repr(C)]
# struct GlobalState {
#     value: i32
# }
#
# impl GlobalState {
#     const fn new() -> GlobalState {
#         GlobalState { value: 0 }
#     }
# }

static mut STATE: GlobalState = GlobalState::new();

unsafe extern "C" {
    fn example_ffi(state: *mut GlobalState);
}

fn main() {
    unsafe {
        // Change from this:
        //     example_ffi(&mut STATE as *mut GlobalState);
        // to this:
        example_ffi(&raw mut STATE);
    }
}
```

Just beware that you still need to uphold the aliasing constraints around mutable pointers. This may require some internal or external synchronization or proofs about how it is used across threads, interrupt handlers, and reentrancy.

## `UnsafeCell` with `Sync`

[`UnsafeCell`](../../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md) does not impl `Sync`, so it cannot be used in a `static`. You can create your own wrapper around [`UnsafeCell`](../../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md) to add a `Sync` impl so that it can be used in a `static` to implement interior mutability. This approach can be useful if you have external locks or other guarantees that uphold the safety invariants required for mutable pointers.

Note that this is largely the same as the [raw pointers](#raw-pointers) example. The wrapper helps to emphasize how you are using the type, and focus on which safety requirements you should be careful of. But otherwise they are roughly the same.

```rust,edition2024
# use std::cell::UnsafeCell;
#
# fn with_interrupts_disabled<T: Fn()>(f: T) {
#     // A real example would disable interrupts.
#     f();
# }
#
# #[repr(C)]
# struct GlobalState {
#     value: i32,
# }
#
# impl GlobalState {
#     const fn new() -> GlobalState {
#         GlobalState { value: 0 }
#     }
# }

#[repr(transparent)]
pub struct SyncUnsafeCell<T>(UnsafeCell<T>);

unsafe impl<T: Sync> Sync for SyncUnsafeCell<T> {}

static STATE: SyncUnsafeCell<GlobalState> = SyncUnsafeCell(UnsafeCell::new(GlobalState::new()));

fn set_value(value: i32) {
    with_interrupts_disabled(|| {
        let state = STATE.0.get();
        unsafe {
            // SAFETY: This value is only ever read in our interrupt handler,
            // and interrupts are disabled, and we only use this in one thread.
            (*state).value = value;
        }
    });
}
```

The standard library has a nightly-only (unstable) variant of [`UnsafeCell`](../../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md) called [`SyncUnsafeCell`](../../../core/cell/sync-unsafe-cell-struct/sync-unsafe-cell-struct.md). This example above shows a very simplified version of the standard library type, but would be used roughly the same way. It can provide even better isolation, so do check out its implementation for more details.

This example includes a fictional `with_interrupts_disabled` function which is the type of thing you might see in an embedded environment. For example, the [`critical-section`](https://crates.io/crates/critical-section) crate provides a similar kind of functionality that could be used for an embedded environment.

## Safe references

In some cases it may be safe to create a reference of a `static mut`. The whole point of the [`static_mut_refs`](../../../compiler/lint-list/editions/static-mut-refs-lint.md) lint is that this is very hard to do correctly! However, that's not to say it is *impossible*. If you have a situation where you can guarantee that the aliasing requirements are upheld, such as guaranteeing the static is narrowly scoped (only used in a small module or function), has some internal or external synchronization, accounts for interrupt handlers and reentrancy, panic safety, drop handlers, etc., then taking a reference may be fine.

There are two approaches you can take for this. You can either allow the [`static_mut_refs`](../../../compiler/lint-list/editions/static-mut-refs-lint.md) lint (preferably as narrowly as you can), or convert raw pointers to a reference, as with `&mut *&raw mut MY_STATIC`.

### Short-lived references

If you must create a reference to a `static mut`, then it is recommended to minimize the scope of how long that reference exists. Avoid squirreling the reference away somewhere, or keeping it alive through a large section of code. Keeping it short-lived helps with auditing, and verifying that exclusive access is maintained for the duration. Using pointers should be your default unit, and only convert the pointer to a reference on demand when absolutely required.

Source: [`static-mut-references`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/static-mut-references.html#raw-pointers).
