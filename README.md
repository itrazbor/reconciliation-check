# reconciliation-check

Minimal teaching example from [ITRAZBOR](https://www.itrazbor.ru/) showing why matching shift totals is not enough to close a post-outage incident.

## Case: 4,700 RUB matches in both systems

After a network outage, both the store POS export and the central ledger contain four rows and total **4,700 RUB** (3 sales, 1 cancellation).

### Store export
| ID | Amount | Status |
| --- | ---: | --- |
| `K-410` | 900 | sale |
| `K-411` | 1,200 | sale |
| `K-412` | 1,200 | cancel |
| `K-413` | 2,600 | sale |

### Central ledger
| ID | Amount | Status |
| --- | ---: | --- |
| `K-410` | 900 | sale |
| `K-411` | 1,200 | cancel |
| `K-412` | 1,200 | sale |
| `K-413` | 2,600 | sale |

Totals agree (`900 + 1,200 + 2,600 = 4,700`), row counts agree (`4 == 4`), and every ID appears once. Yet **status diverges on `K-411` and `K-412`**.

## Rule

- Never close a reconciliation ticket based on totals alone.
- Compare `(id, amount, status)` row by row for the same processing cutoff.
- Mark any unverified cause as `?` until primary logs confirm where the records diverged.
- Do not resend an entire shift before inspecting history for the mismatched IDs.

## Source and links

- Interactive scenario (Atlas): https://www.itrazbor.ru/atlas#BCM
- Site: https://www.itrazbor.ru/
- Hashnode: https://itrazbor.hashnode.dev/

*Teaching example only. No client data or production credentials.*
