# Unstable library features: locks, condition variables and channels

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `deadline_api` | `Receiver::recv_deadline` | [#46316](https://github.com/rust-lang/rust/issues/46316) |
| `exclusive_wrapper` | `SyncView::async_call`, `SyncView::CallOnceFuture`, `SyncView::from_mut` and 24 more | [#98407](https://github.com/rust-lang/rust/issues/98407) |
| `lock_value_accessors` | `RwLock::set`, `Mutex::get_cloned`, `RwLock::replace` and 6 more | [#133407](https://github.com/rust-lang/rust/issues/133407) |
| `mapped_lock_guards` | `MappedRwLockWriteGuard::map`, `sync::nonpoison::rwlock::MappedRwLockReadGuard`, `sync::nonpoison::mutex::MutexGuard::map` and 35 more | [#117108](https://github.com/rust-lang/rust/issues/117108) |
| `mpmc_channel` | `sync::mpmc::TryIter`, `Sender::send_deadline`, `Receiver::clone` and 54 more | [#126840](https://github.com/rust-lang/rust/issues/126840) |
| `mpsc_is_disconnected` | `Receiver::is_disconnected`, `Sender::is_disconnected` | [#153668](https://github.com/rust-lang/rust/issues/153668) |
| `mutex_data_ptr` | `Mutex::data_ptr` | [#140368](https://github.com/rust-lang/rust/issues/140368) |
| `nonpoison_condvar` | `sync::nonpoison::condvar::Condvar::notify_one`, `sync::nonpoison::condvar::Condvar`, `sync::nonpoison::condvar::Condvar::notify_all` and 7 more | [#134645](https://github.com/rust-lang/rust/issues/134645) |
| `nonpoison_mutex` | `sync::nonpoison::mutex::Mutex::try_lock`, `sync::nonpoison::mutex::MutexGuard`, `Mutex::get_mut` and 12 more | [#134645](https://github.com/rust-lang/rust/issues/134645) |
| `nonpoison_rwlock` | `sync::nonpoison::rwlock::RwLock::read`, `sync::nonpoison::rwlock::RwLock::write`, `RwLock::into_inner` and 20 more | [#134645](https://github.com/rust-lang/rust/issues/134645) |
| `oneshot_channel` | `Receiver::fmt`, `TryRecvError::from`, `RecvTimeoutError::from` and 14 more | [#143674](https://github.com/rust-lang/rust/issues/143674) |
| `reentrant_lock` | `ReentrantLockGuard::drop`, `ReentrantLock::default`, `ReentrantLock::into_inner` and 10 more | [#121440](https://github.com/rust-lang/rust/issues/121440) |
| `reentrant_lock_data_ptr` | `ReentrantLock::data_ptr` | [#140368](https://github.com/rust-lang/rust/issues/140368) |
| `rwlock_data_ptr` | `RwLock::data_ptr` | [#140368](https://github.com/rust-lang/rust/issues/140368) |
| `sync_nonpoison` | `WouldBlock::fmt`, `sync::nonpoison::TryLockResult`, `sync::nonpoison::WouldBlock` and 1 more | [#134645](https://github.com/rust-lang/rust/issues/134645) |
| `sync_poison_mod` | `sync::poison` | [#134646](https://github.com/rust-lang/rust/issues/134646) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
