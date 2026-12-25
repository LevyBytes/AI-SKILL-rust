# `Rc<T>`

- Open when asking when shared ownership is needed, as with the nodes of a graph. [`Rc<T>`, the Reference-Counted Smart Pointer](rc-t-the-reference-counted-smart-pointer.md).
- Open when two lists should share a third and E0382 reports a moved value. [Sharing Data: why `Box` cannot share a cons list](why-box-cannot-share-a-cons-list.md).
- Open when deciding whether to write `Rc::clone(&a)` or `a.clone()` and what is copied. [Sharing a list with `Rc::clone`](sharing-a-list-with-rc-clone.md).
- Open when watching `Rc::strong_count` rise and fall with the scopes. [Cloning to Increase the Reference Count](cloning-to-increase-the-reference-count.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
