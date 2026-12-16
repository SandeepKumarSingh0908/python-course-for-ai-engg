def evaluate_fold(fold_id, y_true, y_pred):
    matches = sum(t == p for t,p in zip(y_true,y_pred))
    accuracy = matches/len(y_true)
    return fold_id,accuracy

# Sample data for three folds
result1 = evaluate_fold(1, [1, 0, 1, 1, 0], [1, 0, 0, 1, 0])
result2 = evaluate_fold(2, [0, 1, 1, 0], [0, 1, 1, 0])
result3 = evaluate_fold(3, [1, 1, 0, 0, 1, 0], [0, 1, 0, 1, 1, 1])

# Unpack each tuple into two variables
fold_a, acc_a = result1
fold_b, acc_b = result2
fold_c, acc_c = result3

print(f"Fold {fold_a}: accuracy = {acc_a:.2f}")
print(f"Fold {fold_b}: accuracy = {acc_b:.2f}")
print(f"Fold {fold_c}: accuracy = {acc_c:.2f}")