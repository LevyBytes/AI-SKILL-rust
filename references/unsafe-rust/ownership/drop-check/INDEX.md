# Drop check

- Open when asking in which order variables, tuple parts and fields are dropped, or using `ManuallyDrop` to control it. [Drop Check: drop order and the outlives relationship](drop-order-and-the-outlives-relationship.md).
- Open when code compiles until `impl Drop` is added to a type with a reference. [Why a destructor makes the borrow fail](why-a-destructor-makes-the-borrow-fail.md).
- Open when a destructor never touches borrowed data and the compiler still refuses it. [Destructors that are safe to accept](destructors-that-are-safe-to-accept.md).
- Open when an unsafe `Drop` impl should promise not to access expired data. [An Escape Hatch: opting out with `may_dangle`](opting-out-with-may-dangle.md).
- Open when a callback or a trait method could reach borrowed data from a destructor, or asking what is left to know about drop checking. [Indirect access through generic parameters](indirect-access-through-generic-parameters.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
