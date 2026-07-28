# 🐾 Mur Programming Language

**Mur** is a minimal, cat-inspired proof-of-concept programming language designed for maximum fun with minimal code footprint!

---

## 🌟 Syntax Keywords

| Mur Syntax | Standard Meaning | Description |
| :--- | :--- | :--- |
| `MurClass` | `class` | Declares a object-oriented class |
| `MurFunction` | `def` / `function` | Declares a function or method |
| `meow` | `var` / `let` | Declares a local variable |
| `purr(...)` | `print(...)` / `console.log(...)` | Outputs messages to console |
| `hisss(...)` | `raise Exception(...)` | Throws an exception |
| `new` | `new` | Instantiates a `MurClass` |

---

## 🚀 Quickstart

### 1. Python CLI Interpreter
Run the interpreter using Python 3:

```bash
python3 mur.py example.mur
```

### 2. Browser Web Playground
Simply open `index.html` in any web browser!

---

## 📝 Example Script (`example.mur`)

```mur
MurClass CatCompanion {
    MurFunction __init__(self, name, mood) {
        self.name = name
        self.mood = mood
    }

    MurFunction speak(self) {
        purr("🐾 " + self.name + " says: Murrrr purrrr!")
    }

    MurFunction check_mood(self) {
        if self.mood == "hungry" {
            purr("😾 " + self.name + " wants treats!")
        } else {
            purr("😸 " + self.name + " is happy!")
        }
    }
}

MurFunction main() {
    meow my_cat = new CatCompanion("Whisker", "hungry")
    my_cat.speak()
    my_cat.check_mood()
}

main()
```
