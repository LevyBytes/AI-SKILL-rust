# `TypeId`: `function_ptr`

```rust
pub const fn function_ptr(self) -> Option<FnPtr>
```

`impl TypeId`. Nightly-only: `type_info`.

Given a `TypeId` that represents a function pointer returns an
[`FnPtr`](../../mem/type-info/fn-ptr-struct.md). When called on something else this returns `None`.

```rust
#![feature(type_info)]
use std::any::TypeId;
use std::mem::type_info::{Abi, FnPtr};

const F: FnPtr = TypeId::of::<fn(u8, u16) -> usize>()
    .function_ptr()
    .expect("TypeId of a function ptr");

assert!(F.inputs() == [TypeId::of::<u8>(), TypeId::of::<u16>()]);
assert!(F.output() == TypeId::of::<usize>());
assert!(F.abi() == Abi::default());
```

```rust
#![feature(type_info)]
# use std::any::TypeId;
# use std::mem::type_info::{Abi, FnPtr};
#
const F: FnPtr = TypeId::of::<unsafe fn()>()
    .function_ptr()
    .expect("TypeId of a function ptr");

assert!(F.inputs() == []);
assert!(F.output() == TypeId::of::<()>());
assert!(F.abi() == Abi::default());
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L657).
