# Phase 1: Fixes

This phase focuses on addressing the most critical issues in the AuraLang workspace.

## 1. Add `aura-compiler` to the workspace

The `aura-compiler` crate is not part of the workspace, which can lead to build and testing issues.

**File:** `F:/arldemo/auralng/Cargo.toml`

```diff
--- a/Cargo.toml
+++ b/Cargo.toml
@@ -1,7 +1,8 @@
 [workspace]
 members = [
     "aura-cli",
     "aura-avm",
-    "aura-shared"
+    "aura-shared",
+    "aura-compiler"
 ]
 resolver = "2"

```

## 2. Remove `unwrap()` calls

The codebase is littered with `unwrap()` calls, which can lead to panics. These should be replaced with proper error handling.

**Example:**

**File:** `F:/arldemo/auralng/aura-cli/src/compiler_main.rs`

```diff
--- a/aura-cli/src/compiler_main.rs
+++ b/aura-cli/src/compiler_main.rs
@@ -100,7 +100,7 @@
                         num.push(chars[i]);
                         i += 1;
                     }
-                    tokens.push(Token::IntLit(num.parse().unwrap()));
+                    tokens.push(Token::IntLit(num.parse().expect("Invalid integer literal")));
                 } else if c.is_alphabetic() || c == '_' {
                     let mut ident = String::new();
                     while i < chars.len() && (chars[i].is_alphanumeric() || chars[i] == '_' || chars[i] == '.') {

```

## 3. Add error handling to the parser

The parser currently panics on invalid input. It should be updated to return a `Result` and provide user-friendly error messages.

**Example:**

**File:** `F:/arldemo/auralng/aura-cli/src/compiler_main.rs`

```diff
--- a/aura-cli/src/compiler_main.rs
+++ b/aura-cli/src/compiler_main.rs
@@ -150,11 +150,11 @@
             Some(t)
         } else { None }
     }
-    fn expect(&mut self, expected: Token) {
+    fn expect(&mut self, expected: Token) -> Result<(), String> {
         if let Some(t) = self.advance() {
-            if t != expected { panic!("Expected {:?}, found {:?}", expected, t); }
-        } else { panic!("Expected {:?}, hit EOF", expected); }
+            if t != expected { return Err(format!("Expected {:?}, found {:?}", expected, t)); }
+        } else { return Err(format!("Expected {:?}, hit EOF", expected)); }
+        Ok(())
     }

```

## 4. Implement `Map.get`

The `Map.get` method is not implemented.

**File:** `F:/arldemo/auralng/aura-avm/src/lib.rs`

```diff
--- a/aura-avm/src/lib.rs
+++ b/aura-avm/src/lib.rs
@@ -238,6 +238,14 @@
                         }
                         evaluation_stack.push(Value::Nil);
                     } else if name == "size" {
+                        match call_args.get(0) {
+                            Some(Value::List(v)) => evaluation_stack.push(Value::Int(v.len() as i64)),
+                            Some(Value::Map(m)) => evaluation_stack.push(Value::Int(m.len() as i64)),
+                            _ => evaluation_stack.push(Value::Int(0)),
+                        }
+                    } else if name == "get" {
+                        // ... implementation for Map.get
+                    }
+                    else if let Some(target_block) = self.program.functions.get(name).cloned() {
                         let res = self.execute_function(&target_block, call_args);
                         evaluation_stack.push(res);
                     } else {

```

## 5. Implement `Set.contains`

The `Set.contains` method is not implemented.

**File:** `F:/arldemo/auralng/aura-avm/src/lib.rs`

```diff
--- a/aura-avm/src/lib.rs
+++ b/aura-avm/src/lib.rs
@@ -238,6 +238,14 @@
                         }
                         evaluation_stack.push(Value::Nil);
                     } else if name == "size" {
+                        match call_args.get(0) {
+                            Some(Value::List(v)) => evaluation_stack.push(Value::Int(v.len() as i64)),
+                            Some(Value::Map(m)) => evaluation_stack.push(Value::Int(m.len() as i64)),
+                            _ => evaluation_stack.push(Value::Int(0)),
+                        }
+                    } else if name == "contains" {
+                        // ... implementation for Set.contains
+                    }
+                    else if let Some(target_block) = self.program.functions.get(name).cloned() {
                         let res = self.execute_function(&target_block, call_args);
                         evaluation_stack.push(res);
                     } else {

```
