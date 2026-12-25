# `std::clone` module: `Clone`, `Share` and `CloneToUninit`

- Open when a type should get `.clone()`, by derive or by hand, or its behavior must be understood. [`std::clone::Clone` trait](clone-trait/INDEX.md).
- Open when learning why some types are copied implicitly while others need `.clone()`. [`std::clone` module: explicit copies in short](clone-module.md).
- Open when implementing, calling or bounding on `Share`, a trait for types whose `Clone` operation creates another alias to the same logical resource or shared state. [`std::clone::Share` trait](share-trait.md).
- Open when a new handle to the same resource is made, as with `Rc` or `Arc`. [`Share`: the `share` method](share-method.md).
- Open when implementing, calling or bounding on `CloneToUninit`, a generalization of `Clone` to dynamically-sized types stored in arbitrary containers. [`std::clone::CloneToUninit` trait](clone-touninit-trait.md).
- Open when an unsized value is copied into uninitialized memory and safety or a panic midway matters. [`CloneToUninit`: the `clone_to_uninit` method](clone-to-uninit-method.md).
- Open when implementing, calling or bounding on `TrivialClone`, which indicates that the `Clone` implementation is identical to copying the value. [`std::clone::TrivialClone` trait](trivial-clone-trait.md).
- Open when implementing, calling or bounding on `UseCloned`: trait for objects whose `Clone` impl is lightweight (e.g. reference-counted). [`std::clone::UseCloned` trait](use-cloned-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
