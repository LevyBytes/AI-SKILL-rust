# Upgrading a `Weak` reference to reach the parent

Creating the `leaf` node looks similar to Listing 15-27 with the exception of
the `parent` field: `leaf` starts out without a parent, so we create a new,
empty `Weak<Node>` reference instance.

At this point, when we try to get a reference to the parent of `leaf` by using
the `upgrade` method, we get a `None` value. We see this in the output from the
first `println!` statement:

```text
leaf parent = None
```

When we create the `branch` node, it will also have a new `Weak<Node>`
reference in the `parent` field because `branch` doesn’t have a parent node. We
still have `leaf` as one of the children of `branch`. Once we have the `Node`
instance in `branch`, we can modify `leaf` to give it a `Weak<Node>` reference
to its parent. We use the `borrow_mut` method on the `RefCell<Weak<Node>>` in
the `parent` field of `leaf`, and then we use the `Rc::downgrade` function to
create a `Weak<Node>` reference to `branch` from the `Rc<Node>` in `branch`.

When we print the parent of `leaf` again, this time we’ll get a `Some` variant
holding `branch`: Now `leaf` can access its parent! When we print `leaf`, we
also avoid the cycle that eventually ended in a stack overflow like we had in
Listing 15-26; the `Weak<Node>` references are printed as `(Weak)`:

```text
leaf parent = Some(Node { value: 5, parent: RefCell { value: (Weak) },
children: RefCell { value: [Node { value: 3, parent: RefCell { value: (Weak) },
children: RefCell { value: [] } }] } })
```

The lack of infinite output indicates that this code didn’t create a reference
cycle. We can also tell this by looking at the values we get from calling
`Rc::strong_count` and `Rc::weak_count`.

Source: [`ch15-06`](https://doc.rust-lang.org/1.100.1/book/ch15-06-reference-cycles.html#adding-a-reference-from-a-child-to-its-parent).
