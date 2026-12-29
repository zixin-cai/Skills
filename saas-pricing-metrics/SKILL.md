---
name: saas-pricing-metrics
description: Evaluate SaaS pricing and packaging, value metrics, recurring revenue, retention, churn and unit economics. Use for tier design, usage-based pricing, cohort reconciliation, price-change scenarios and breakeven analysis.
---

# SaaS pricing and metrics

Identify the decision first. For a metrics question, deliver the reconciled calculation and interpretation. For pricing, connect the proposed billing unit and plan boundaries to customer value, exposure to bill changes and the economics of serving the customer.

## Set the measurement contract

State the currency, period, effective date, customer unit, eligible population and reporting convention. Distinguish accounts from subscriptions and seats. Normalize recurring contracts to a common monthly basis. Keep bookings, cash receipts, invoiced totals, recognized revenue and recurring run rate separate.

Document treatment of discounts, credits, trials, taxes, one-time fees, pauses, reactivations, plan changes and exchange rates. Separate contracted minimums from variable consumption. For highly seasonal usage, show actual usage and an explicitly labeled normalized estimate. Never silently treat a peak month as recurring commitment.

## Reconcile the base

Use one opening cohort and a consistent account identifier. Net changes within an account at the chosen reporting grain, then explain material migrations or reversals separately. Treat contraction and churn as positive loss amounts in the formulas below.

| Measure | Calculation and interpretation |
|---|---|
| Closing MRR | Opening monthly recurring revenue + new + reactivated + expansion − contraction − churn, with currency or other adjustments shown separately |
| ARR run rate | 12 × normalized MRR when annualization is meaningful |
| Gross revenue retention | (Opening cohort MRR − contraction − churn) / opening cohort MRR |
| Net revenue retention | (Opening cohort MRR + expansion − contraction − churn) / opening cohort MRR |
| Logo churn | Lost opening customers / opening customers |
| Gross margin | (Revenue − cost of revenue) / revenue for a matched period |
| Acquisition cost | Attributable acquisition spending / new customers acquired, allowing for conversion lag |
| Simple payback in months | Acquisition cost / monthly gross profit per acquired customer, assuming stable positive contribution |

Use only opening members for retention. Explicitly reconcile reactivations according to opening membership. New customers and customers absent at opening do not create retention. Show numerator and denominator. Report undefined rates when the denominator is zero and no finite simple payback when monthly gross profit is nonpositive. For uneven ramp or churn, use cumulative cohort contribution to estimate payback. Estimate lifetime value from observed survival and contribution when available. Mark any extrapolated tail.

## Compare pricing designs

1. Map the customer’s unit of value to candidate billing units such as active users, projects or completed transactions. Check measurability, predictability, ease of explanation, cost exposure and incentives to restrict useful adoption.
2. Define included quantities, minimums, overage rates, rounding, billing frequency, proration, caps and upgrade rules. Distinguish graduated tiers, where each band has its own rate, from volume tiers, where one rate applies to all units.
3. Calculate current and proposed bills for zero use, typical use, just below/at/above every threshold and heavy use. Check for jumps, declining total bills or unclear incentives. Compare absolute and percentage changes. At a zero old price, report the absolute change only.
4. Test the same accounts under both schemes before changing behavior assumptions. Then model lower use, downgrade, churn, expansion and migration timing separately. Show how many accounts face large increases and how much revenue they represent.
5. Lead with downside exposure. State the assumption at which the recommendation changes. Distinguish a modeled willingness to pay from observed conversion or renewal evidence.

## Worked example

A fictional service opens with $10,000 MRR. Opening accounts add $700, downgrade by $300 and churn $500. New accounts add $1,200. There are no other movements.

- Closing MRR is $10,000 + $700 − $300 − $500 + $1,200 = **$11,100**.
- Gross retention is $9,200 / $10,000 = **92%**.
- Net retention is $9,900 / $10,000 = **99%**. Total MRR grew 11% while the opening cohort shrank 1%.

Separately, consider 100 identical accounts moving from $50 to $55 per month. With no other changes, retaining 90 accounts produces $4,950, below the original $5,000. Retaining 91 produces $5,005. The revenue threshold is 91 whole accounts. Recalculate using contribution if support or hosting costs change. The threshold predicts neither churn nor customer acceptance.

## Final checks

Reconcile closing MRR to an independent ending snapshot when supplied. Explain residuals. Verify cohort dates, units, signs, duplicate accounts, threshold arithmetic and annual versus monthly periods. Include missing evidence and the most decision-sensitive input. Deliver analysis only. Never change plans, customer bills, subscriptions or financial records.
