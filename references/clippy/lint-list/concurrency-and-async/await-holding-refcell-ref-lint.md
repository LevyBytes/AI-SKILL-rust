# `clippy::await_holding_refcell_ref` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.49.0.

Message: inside an async function, holding a `RefCell` ref while calling `await`

## What it does

Checks for calls to `await` while holding a `RefCell`, `Ref`, or `RefMut`.

## Why is this bad?

`RefCell` refs only check for exclusive mutable access
at runtime. Holding a `RefCell` ref across an await suspension point
risks panics from a mutable ref shared while other refs are outstanding.

## Known problems

Will report false positive for explicitly dropped refs
([#6353](https://github.com/rust-lang/rust-clippy/issues/6353)). A workaround for this is
to wrap the `.borrow[_mut]()` call in a block instead of explicitly dropping the ref.

## Example

```rust,no_run
# use std::cell::RefCell;
# async fn baz() {}
async fn foo(x: &RefCell<u32>) {
  let mut y = x.borrow_mut();
  *y += 1;
  baz().await;
}

async fn bar(x: &RefCell<u32>) {
  let mut y = x.borrow_mut();
  *y += 1;
  drop(y); // explicit drop
  baz().await;
}
```

Use instead:

```rust,no_run
# use std::cell::RefCell;
# async fn baz() {}
async fn foo(x: &RefCell<u32>) {
  {
     let mut y = x.borrow_mut();
     *y += 1;
  }
  baz().await;
}

async fn bar(x: &RefCell<u32>) {
  {
    let mut y = x.borrow_mut();
    *y += 1;
  } // y dropped here at end of scope
  baz().await;
}
```

Source: [`await_holding_invalid.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/await_holding_invalid.rs#L116).
