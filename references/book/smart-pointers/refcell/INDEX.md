# `RefCell<T>` and interior mutability

- Open when choosing between `Box<T>`, `Rc<T>` and `RefCell<T>`. [`RefCell<T>` and the Interior Mutability Pattern: Enforcing Borrowing Rules at Runtime](enforcing-borrowing-rules-at-runtime.md).
- Open when a value should look immutable to others while its own methods change it. [Using Interior Mutability](using-interior-mutability.md).
- Open when a test needs a stand-in for a messenger that takes `&self`. [Testing with Mock Objects: a `LimitTracker` that sends messages](a-limit-tracker-that-sends-messages.md).
- Open when a test double cannot push to its vector in a method with `&self`, and E0596 follows. [A mock object rejected by the borrow checker](a-mock-object-rejected-by-the-borrow-checker.md).
- Open when using `borrow_mut` in a trait method and `borrow` in the assertion. [A mock object that records messages in a `RefCell`](a-mock-object-that-records-messages-in-a-ref.md).
- Open when two mutable borrows in one scope compile but panic with `BorrowMutError`. [Tracking Borrows at Runtime with `borrow` and `borrow_mut`](tracking-borrows-at-runtime.md).
- Open when a value has several owners and any of them may change it. [Allowing Multiple Owners of Mutable Data with `Rc<RefCell<T>>`](allowing-multiple-owners-of-mutable-data.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
