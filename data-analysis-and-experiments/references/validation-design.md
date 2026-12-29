# Validate predictions from repeated measurements

Choose the validation design before fitting or comparing models. Before evaluating predictions, state the prediction time, available information, target unit and outcome. Identify which generalization claims cannot be checked if IDs or timestamps are missing.

## How many new devices do eight readings represent?

In this synthetic example, predict the operating class y from static sensor offset x in millivolts. Each device has two readings under one condition. Fix a one-dimensional nearest-neighbor classifier that copies the class of the training row closest in absolute x distance. Exclude device ID from the features.

| Device | First x | Second x | y |
|---|---:|---:|---:|
| A | 0 | 0.1 | 0 |
| B | 1 | 1.1 | 1 |
| C | 10 | 10.1 | 1 |
| D | 11 | 11.1 | 0 |

Use two folds for each split. Train on four rows and test on four, then reverse the halves so each row counts once.

- **Split by reading order.** Train on first readings and test on second readings, then swap. Within-device distance is 0.1 and across devices it is at least 0.9. All eight predictions are correct. For new-device prediction, repeated readings leak identity even without the ID column.
- **Split by device.** Training on A and C predicts 0 for both B readings and 1 for both D readings. Reversing predicts 1 for A and 0 for C. Accuracy falls to 0/8, below the always-zero baseline of 4/8.

The 100 percentage point gap illustrates how the split changes the question. Four held-out devices across folds cannot establish the typical bias.

## Match the outer test to deployment

| Prediction target | Design and checks |
|---|---|
| New devices from the same batch | Hold out entire devices and verify disjoint IDs. Keep repeats, slices and augmented copies with their original device. |
| A new production batch | Hold out whole batches. If devices must also be new, check both intersections. Link records sharing either device or batch into connected groups. One remaining group prevents joint validation. |
| Future readings from known devices | Roll the cutoff forward. Use only training labels available at each cutoff and restrict features to information available at prediction time. With a 24-hour label delay, a morning reading has no label by noon that day. |
| New devices commissioned in the future | Restrict both time and identity. Test only devices first commissioned after the cutoff. Confirm commissioning records so missing history cannot create false new devices. |

## Repeat selection inside each outer training set

1. Prespecify the primary metric, baseline and candidates. Split inner folds using the same group or time rules. Fit imputation, scaling and feature selection only on inner training rows. Select the model, parameters and threshold using inner validation rows. With too few groups, fix the procedure in advance and skip tuning.
2. Refit the selected procedure on all outer training rows and predict the outer test once. Changes made after seeing outer results require fresh confirmation data. The fixed classifier above needs no inner search.
3. Keep group IDs, time boundaries, label availability times, outcomes and predictions for every fold. Average per-device error rates for equal device weighting, or aggregate rows when costs accrue per reading. Report independent device count, worst device and baseline gap. Repeated readings and folds with overlapping training data are dependent.

## Sources

Adapted from K-Dense’s [experimental design skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/experimental-design/SKILL.md) and [predictive modeling guide](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/docs/skill-guides/scikit-learn.md). This guide applies independent replication, within-fold preprocessing and held-out evaluation to device measurements and adds the example, crossed groups, delayed labels and nested checks.

See [K-Dense-AI · MIT](../THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) for attribution and license terms.
