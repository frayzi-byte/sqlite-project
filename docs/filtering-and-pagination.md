# Filtering and Pagination in FastAPI (Teaching Guide)

This document explains how filtering and pagination work in this project, using the `GET /products` endpoint.

## Why These Features Matter

In real-world backends, listing all records at once is usually not enough.

- Filtering helps users get only the data they need.
- Pagination keeps responses fast and small.
- Together, they improve performance and user experience.

## Request Flow in This Project

For `GET /products`, the flow is:

1. `router` receives query parameters (`min_price`, `max_price`, `page`, `size`, `sort`)
2. `service` applies business validation (for example, `min_price <= max_price`)
3. `crud` builds and executes the SQLAlchemy query
4. SQLite returns the final result

Flow summary:

`request -> router -> service -> crud/db -> response`

## 1) Filtering

Filtering means returning only items that match conditions.

In this API:

- `min_price` filters products with `price >= min_price`
- `max_price` filters products with `price <= max_price`

Example request:

```http
GET /products?min_price=100&max_price=500
```

### How It Works in Code

In `app/crud/product_crud.py`, the query starts as:

```python
query = db.query(Product)
```

Then filters are added only if parameters are provided:

```python
if min_price is not None:
    query = query.filter(Product.price >= min_price)
if max_price is not None:
    query = query.filter(Product.price <= max_price)
```

This pattern is called **dynamic query building**.

### Validation Rule

In `app/services/product_service.py`, there is a business rule:

- if both values exist and `min_price > max_price`, return HTTP 400.

Why this is important:

- it prevents invalid ranges
- keeps API behavior predictable

## 2) Pagination

Pagination means splitting results into pages.

In this API:

- `page` = which page to read (starts at 1)
- `size` = number of items per page

Example request:

```http
GET /products?page=2&size=10
```

This means:

- skip page 1 (first 10 items)
- return the next 10 items

### Pagination Math

The offset formula is:

```text
offset = (page - 1) * size
```

In code:

```python
offset = (page - 1) * size
return query.offset(offset).limit(size).all()
```

So:

- `page=1`, `size=10` -> `offset=0` (items 1-10)
- `page=2`, `size=10` -> `offset=10` (items 11-20)
- `page=3`, `size=10` -> `offset=20` (items 21-30)

## How Filtering + Pagination Work Together

Order of operations in the query:

1. Apply filters (`WHERE`)
2. Apply sorting (`ORDER BY`)
3. Apply pagination (`OFFSET` + `LIMIT`)

This is exactly what you want in most APIs:

- first choose the subset
- then order it
- then return only one page of it

## Practical Examples

Only filter:

```http
GET /products?min_price=200&max_price=800
```

Only pagination:

```http
GET /products?page=1&size=5
```

Filter + pagination:

```http
GET /products?min_price=100&max_price=1000&page=2&size=20
```

Filter + pagination + sorting:

```http
GET /products?min_price=100&max_price=1000&page=1&size=10&sort=price_desc
```

## Where to Look in the Code

- Router parameters: `app/routers/product_router.py`
- Validation/business rule: `app/services/product_service.py`
- SQLAlchemy filtering/pagination query: `app/crud/product_crud.py`

## Common Mistakes (and How to Avoid Them)

1. Forgetting validation for invalid ranges.
   Use a service-layer rule for `min_price > max_price`.

2. Applying pagination before filters.
   Always filter first, then paginate.

3. Not setting limits for `size`.
   Keep a max value (this project uses `size <= 100`).

4. Returning everything without pagination defaults.
   Use safe defaults (`page=1`, `size=10`).

## Teaching Summary

- Filtering narrows data.
- Pagination slices data into pages.
- Both are implemented through query parameters.
- Service layer handles validation.
- CRUD layer handles SQLAlchemy query composition.

This is the same pattern used in production APIs.
