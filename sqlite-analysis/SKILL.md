---
name: sqlite-analysis
description: Explore a SQLite file read-only, trace table relationships, write an analytical query, reconcile inflated totals or diagnose a slow SELECT with EXPLAIN QUERY PLAN. Use for inspection and analysis without database changes.
---

# Analyze SQLite data read-only

Identify the selected database, permitted tables and question. Define what one output row represents, which records qualify, the time zone, units and treatment of missing values. Keep sensitive fields out of samples and reports.

## Establish a read-only session

Use the existing SQLite shell only if it supports read-only access. On a POSIX host, the following example skips user initialization and lists schema objects without returning business records. Substitute an existing database.

```sh
sqlite3 -readonly -init /dev/null -bail -header -column "study.db" \
  "SELECT type, name FROM sqlite_schema WHERE type IN ('table','view') ORDER BY type, name LIMIT 100"
```

If opening fails, verify the path, permissions and availability of associated journal files. Do not create a replacement, force recovery or mark a live database immutable. A busy or changing source may require a consistent snapshot supplied by its owner. Avoid arbitrary extensions, shell directives from input and unknown SQL functions.

## Establish relationships

Use the same read-only connection settings for subsequent commands. Replace example names with verified identifiers.

```sql
PRAGMA table_info('orders');
PRAGMA foreign_key_list('items');
PRAGMA index_list('items');
```

Check composite keys as a unit. Foreign key declarations describe intent. Test missing parent rows and duplicate join keys separately when feasible. For an entity diagram, label inferred links and show optionality only where supported by constraints or observations. A nullable foreign key permits an absent parent reference.

## Diagnose inflated totals

Suppose one order has two items and three payments. Joining both child tables directly produces six rows. The item sum triples and the payment sum doubles. Distinct amounts would also merge legitimate equal payments. Aggregate each child table to one row per order first.

```sql
WITH chosen AS (
  SELECT id FROM orders WHERE id BETWEEN 100 AND 110
), billed AS (
  SELECT order_id, SUM(amount_cents) AS due
  FROM items JOIN chosen ON chosen.id = items.order_id
  GROUP BY order_id
), paid AS (
  SELECT order_id, SUM(amount_cents) AS received
  FROM payments JOIN chosen ON chosen.id = payments.order_id
  GROUP BY order_id
)
SELECT c.id, b.due, p.received
FROM chosen AS c
LEFT JOIN billed AS b ON b.order_id = c.id
LEFT JOIN paid AS p ON p.order_id = c.id
ORDER BY c.id;
```

Expect one row for every chosen order if `orders.id` is unique. Check an order with no payments. Preserve NULL until the business meaning of missing payments is known. Compare each subtotal with an independent sum over the corresponding child rows. Verify that all amounts share a currency.

## Investigate cost

Prefix a reviewed SELECT with `EXPLAIN QUERY PLAN` before running an expensive query. Compare scans, index searches and temporary sorting against table size and filter selectivity. A full scan can be appropriate when most rows qualify. A result limit may still require sorting the entire input. Prefer selective ranges and a stable order for previews.

Return the SQL, parameters, grain, validation counts, uncertainty and any plan observations. Describe potential indexes as recommendations only. Distinguish a proposed query from one actually executed.
