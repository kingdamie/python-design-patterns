# Design Patterns in Python

This is practice work from AFEX's design patterns learning task. It implements the 7 patterns covered in
[Design Patterns Tutorial | Build Scalable Python Applications](https://www.youtube.com/watch?v=0fc6hvk4sZw).

Each file in `patterns/` shows the problem written **without** the pattern, then the
same problem refactored **with** the pattern. Each file also has a runnable `demo()`.

| # | Pattern | Type | Example | File |
|---|---------|------|---------|------|
| 1 | Singleton | Creational | Airport control tower: only one ever exists | [`singleton.py`](patterns/singleton.py) |
| 2 | Factory | Creational | Pizza shop creates pizzas by name | [`factory.py`](patterns/factory.py) |
| 3 | Builder | Creational | Build a custom house step by step | [`builder.py`](patterns/builder.py) |
| 4 | Adapter | Structural | Wrap a legacy `BankService` to fit a `pay()` interface | [`adapter.py`](patterns/adapter.py) |
| 5 | Observer | Behavioural | Stock price notifies dashboard, email and SMS | [`observer.py`](patterns/observer.py) |
| 6 | Strategy | Behavioural | Swap payment methods at runtime | [`strategy.py`](patterns/strategy.py) |
| 7 | State | Behavioural | Vending machine: idle, has money, out of stock | [`state.py`](patterns/state.py) |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python main.py              # run every demo
python main.py strategy     # run one pattern
python -m patterns.state    # or run a file directly
```

## Test

```bash
pytest -v
```

## Key takeaways

- **Singleton**: control creation so a class has only one instance (`__new__`).
- **Factory**: move "which class do I create?" into one place, so callers never write `if type == ...`.
- **Builder**: replace long constructors with readable, chainable steps.
- **Adapter**: make incompatible interfaces work without editing the original class.
- **Observer**: the subject notifies subscribers, so they stay loosely coupled.
- **Strategy**: each algorithm gets its own class, so behaviour can be swapped at runtime (Open/Closed principle).
- **State**: each state gets its own class instead of giant if/else blocks.

Factory and Strategy can look alike. Factory decides **which object to create**. Strategy decides **which behaviour to run**.
