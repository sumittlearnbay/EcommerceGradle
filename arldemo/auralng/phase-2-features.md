# Phase 2: Features

This phase focuses on implementing the missing language features.

## 1. Implement `while` loops

The `while` loop is a basic control flow structure that is currently missing.

**`aura-shared/src/lib.rs`**
```diff
--- a/aura-shared/src/lib.rs
+++ b/aura-shared/src/lib.rs
@@ -17,6 +17,7 @@
     MapPut,
     Match(Vec<(Value, usize)>),
     ForLoop(String, String),
-    ForLoopEnd(usize),
+    ForLoopEnd(usize),
+    WhileLoop,
+    WhileLoopEnd(usize),
     Trait(String, Vec<String>),
     Impl(String, String),
     Generic(String, String),

```

**`aura-cli/src/compiler_main.rs`**
*   Add `While` token.
*   Add `While` statement to the parser.
*   Add bytecode generation for `while` loops.

**`aura-avm/src/lib.rs`**
*   Add handlers for `WhileLoop` and `WhileLoopEnd` opcodes.

## 2. Implement `break` and `continue`

`break` and `continue` are essential for controlling loop execution.

**`aura-shared/src/lib.rs`**
```diff
--- a/aura-shared/src/lib.rs
+++ b/aura-shared/src/lib.rs
@@ -20,6 +20,8 @@
     ForLoopEnd(usize),
     WhileLoop,
     WhileLoopEnd(usize),
+    Break(usize),
+    Continue(usize),
     Trait(String, Vec<String>),
     Impl(String, String),
     Generic(String, String),

```

**`aura-cli/src/compiler_main.rs`**
*   Add `Break` and `Continue` tokens.
*   Add `Break` and `Continue` statements to the parser.
*   Add bytecode generation for `break` and `continue`.

**`aura-avm/src/lib.rs`**
*   Add handlers for `Break` and `Continue` opcodes.

## 3. Implement full support for enums

Enums are only partially supported.

**`aura-cli/src/compiler_main.rs`**
*   Add parser rules for enums.
*   Add bytecode generation for enums.

**`aura-avm/src/lib.rs`**
*   Add full support for enums in the AVM.

## 4. Implement full support for `match` expressions

`match` expressions are only partially supported.

**`aura-cli/src/compiler_main.rs`**
*   Add parser rules for `match` expressions.
*   Add bytecode generation for `match` expressions.

**`aura-avm/src/lib.rs`**
*   Add full support for `match` expressions in the AVM.

## 5. Implement full support for `for` loops

`for` loops are only partially supported.

**`aura-cli/src/compiler_main.rs`**
*   Add parser rules for `for` loops.
*   Add bytecode generation for `for` loops.

**`aura-avm/src/lib.rs`**
*   Add full support for `for` loops in the AVM.
