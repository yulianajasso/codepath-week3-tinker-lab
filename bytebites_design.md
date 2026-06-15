# ByteBites Object Model — Design

Source of truth: [`bytebites_spec.md`](./bytebites_spec.md). This design stays within the
four core classes — `Customer`, `MenuItem`, `Menu`, `Order` — and adds nothing the
feature request does not call for.

## Class diagram (Mermaid)

```mermaid
classDiagram
    class Customer {
        -String name
        -List~Order~ purchaseHistory
        +getName() String
        +getPurchaseHistory() List~Order~
        +addOrder(Order) void
        +isLegitimate() boolean
    }

    class MenuItem {
        -String name
        -double price
        -String category
        -int popularityRating
        +getName() String
        +getPrice() double
        +getCategory() String
        +getPopularityRating() int
        +setPopularityRating(int) void
    }

    class Menu {
        -List~MenuItem~ items
        +addItem(MenuItem) void
        +removeItem(MenuItem) void
        +filterByCategory(String) List~MenuItem~
        +sortByPopularity() List~MenuItem~
        +getItems() List~MenuItem~
    }

    class Order {
        -List~MenuItem~ items
        +addItem(MenuItem) void
        +calculateTotal() double
        +getItems() List~MenuItem~
    }

    Menu "1" *-- "0..*" MenuItem : owns (composition)
    Order "1" o-- "1..*" MenuItem : references (aggregation)
    Customer "1" --> "0..*" Order : has history (association)
```

## Class diagram (ASCII)

```
        ┌───────────────────────────────┐
        │           Customer            │
        ├───────────────────────────────┤
        │ - name: String                │
        │ - purchaseHistory: List<Order>│
        ├───────────────────────────────┤
        │ + getName()                   │
        │ + getPurchaseHistory()        │
        │ + addOrder(Order)             │
        │ + isLegitimate(): boolean     │
        └───────────────────────────────┘
                 │ 1
                 │  has history (association)
                 ▼ 0..*
        ┌───────────────────────────────┐
        │             Order             │
        ├───────────────────────────────┤
        │ - items: List<MenuItem>       │
        ├───────────────────────────────┤
        │ + addItem(MenuItem)           │
        │ + calculateTotal(): double    │
        │ + getItems()                  │
        └───────────────────────────────┘
                 │ 1
                 │  references (aggregation, hollow ◇)
                 ◇ 1..*
        ┌───────────────────────────────┐         ┌──────────────────────────────┐
        │           MenuItem            │ 0..*  1 │            Menu              │
        ├───────────────────────────────┤◆────────├──────────────────────────────┤
        │ - name: String                │  owns   │ - items: List<MenuItem>      │
        │ - price: double               │ (compo- ├──────────────────────────────┤
        │ - category: String            │  sition)│ + addItem(MenuItem)          │
        │ - popularityRating: int       │         │ + removeItem(MenuItem)       │
        ├───────────────────────────────┤         │ + filterByCategory(String)   │
        │ + getName()                   │         │ + sortByPopularity()         │
        │ + getPrice()                  │         │ + getItems()                 │
        │ + getCategory()               │         └──────────────────────────────┘
        │ + getPopularityRating(): int  │
        │ + setPopularityRating(int)    │
        └───────────────────────────────┘
```

## Attributes

| Class | Attribute | Type | Source phrase in spec |
|-------|-----------|------|-----------------------|
| Customer | name | String | "tracking their names" |
| Customer | purchaseHistory | List\<Order\> | "their past purchase history" |
| MenuItem | name | String | "track the name … for every item" |
| MenuItem | price | double | "price" |
| MenuItem | category | String | "category" |
| MenuItem | popularityRating | int | "popularity rating" |
| Menu | items | List\<MenuItem\> | "holds all items" |
| Order | items | List\<MenuItem\> | "store the selected items" |

## Methods

| Class | Method | Purpose (spec phrase) |
|-------|--------|-----------------------|
| Customer | getName() / getPurchaseHistory() | Accessors for tracked fields |
| Customer | addOrder(Order) | Record an order into purchase history |
| Customer | isLegitimate(): boolean | "verify they are real users" |
| MenuItem | getName/getPrice/getCategory/getPopularityRating | Accessors for tracked fields |
| MenuItem | setPopularityRating(int) | Rating changes over time as items sell |
| Menu | addItem / removeItem / getItems | Manage the collection of items |
| Menu | filterByCategory(String) | "filter by category such as Drinks or Desserts" |
| Menu | sortByPopularity(): List\<MenuItem\> | Browse items most-popular-first (popularityRating, descending); returns a new list |
| Order | addItem(MenuItem) / getItems | Build the transaction's item set |
| Order | calculateTotal(): double | "compute the total cost" |

## Relationships

| From | To | Type | Multiplicity | Rationale |
|------|----|------|--------------|-----------|
| Menu | MenuItem | Composition (◆) | 1 → 0..* | Menu owns its items; they don't exist independently of the menu |
| Order | MenuItem | Aggregation (◇) | 1 → 1..* | Order references shared items but does not own them; an order has at least one item |
| Customer | Order | Association (→) | 1 → 0..* | Customer keeps an order history; no ownership / lifecycle coupling |

## Design notes

- **`popularityRating` is a mutable `int`.** Popularity changes as items sell, so a setter
  is provided; a read-only field would force rebuilding the item to update it.
- **`isLegitimate()` is kept.** The feature request states verification as a system need
  ("so the system can verify they are real users"), so the method realizes a stated
  capability rather than adding speculative behavior.
- **No back-reference from `Order` to `Customer`.** The spec describes an order only as a
  transaction of items plus a total; the customer keeps the history, not the reverse.
- **Scope held to four classes.** No extra classes, inheritance, or abstractions were
  introduced, per the project's simplicity rule.
