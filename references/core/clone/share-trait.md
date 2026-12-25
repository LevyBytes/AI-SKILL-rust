# `std::clone::Share` trait

`std::clone::Share`, also `core::clone::Share`.

```rust
pub trait Share: Clone
```

Nightly-only: `share_trait`.

A trait for types whose [`Clone`](clone-trait/clone-trait-and-additional-implementors.md) operation creates another alias to the same
logical resource or shared state.

`Share` refines the meaning of [`Clone`](clone-trait/clone-trait-and-additional-implementors.md) for types where cloning a value
creates another handle, reference, or alias to the same logical resource or
shared state, rather than an independent owned value. The distinction is
semantic, not operational: `Share` does not mean merely that cloning is
cheap, constant-time, allocation-free, or convenient.

`Share` is a third way to think about creating another usable value:

* [`Copy`](../marker/copy-trait/copy-trait.md) may duplicate a value implicitly.
* [`Clone`](clone-trait/clone-trait-and-additional-implementors.md) explicitly creates another value.
* `Share` explicitly creates another value that aliases the same underlying
  logical resource or shared state.

`Share` is not a replacement for either [`Copy`](../marker/copy-trait/copy-trait.md) or [`Clone`](clone-trait/clone-trait-and-additional-implementors.md), and neither
trait implies it. For example, integers are [`Copy`](../marker/copy-trait/copy-trait.md) but not `Share`, because
copying an integer creates an independent value. Likewise, not every cheap
[`Clone`](clone-trait/clone-trait-and-additional-implementors.md) implementation is `Share`.

Shared references, `Rc<T>`, `Arc<T>`, `Sender<T>`, and `SyncSender<T>` are
examples of types that can be shared this way. Types such as `Vec<T>`,
`String`, `Box<T>`, owned collections, and similar owned values are not
`Share`, even though they implement [`Clone`](clone-trait/clone-trait-and-additional-implementors.md), because cloning them creates
independent owned storage or value ownership. Mutable references (`&mut T`)
are neither `Clone` nor `Share`, because you cannot have two active at once.

Calling [`share`](share-method.md) is equivalent to calling [`clone`](clone-trait/clone-and-clone-from.md#clone)
for implementors, but communicates that the resulting value aliases the same
underlying resource. The `share` method is final, so implementors should
define the operation through [`Clone::clone`](clone-trait/clone-and-clone-from.md#clone) and implement `Share` only when
those cloning semantics are clone-as-alias semantics.

## Examples

```rust
#![feature(share_trait)]

use std::cell::Cell;
use std::clone::Share;
use std::rc::Rc;
use std::sync::{
    Arc,
    atomic::{AtomicUsize, Ordering},
};

let value = 1;
let reference = &value;
assert!(std::ptr::eq(reference, reference.share()));

let rc = Rc::new(Cell::new(2));
let shared_rc = rc.share();
assert!(Rc::ptr_eq(&rc, &shared_rc));
shared_rc.set(3);
assert_eq!(rc.get(), 3);

let arc = Arc::new(AtomicUsize::new(4));
let shared_arc = arc.share();
assert!(Arc::ptr_eq(&arc, &shared_arc));
shared_arc.store(5, Ordering::Relaxed);
assert_eq!(arc.load(Ordering::Relaxed), 5);
```

```rust
#![feature(share_trait)]

use std::clone::Share;
use std::sync::mpsc::{channel, sync_channel};

let (sender, receiver) = channel();
let shared_sender = sender.share();
sender.send(1).unwrap();
shared_sender.send(2).unwrap();

let mut received = [receiver.recv().unwrap(), receiver.recv().unwrap()];
received.sort();
assert_eq!(received, [1, 2]);

let (sync_sender, sync_receiver) = sync_channel(2);
let shared_sync_sender = sync_sender.share();
sync_sender.send(3).unwrap();
shared_sync_sender.send(4).unwrap();

let mut received = [sync_receiver.recv().unwrap(), sync_receiver.recv().unwrap()];
received.sort();
assert_eq!(received, [3, 4]);
```

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L382).
