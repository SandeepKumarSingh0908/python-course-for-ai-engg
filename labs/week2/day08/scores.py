fold_scores = [0.82, 0.79, 0.91, 0.68, 0.85, 0.90, 0.73, 0.88, 0.77, 0.84]
# Sort
sorted_copy = sorted(fold_scores)
print(f"Sorted Copy: {sorted_copy}")

# Filter
filtered_list = [score for score in fold_scores if score >= 0.80]
print(f"Filtered List: {filtered_list}")

# Labelled List
labelled_list = ["pass" if score >= 0.80 else "fail" for score in fold_scores]
print(f"Labelled List: {labelled_list}")

#Calculate Mean
print(f"Mean: {sum(fold_scores)/len(fold_scores)}")

#Generator Use Case
generator = (score for score in fold_scores if score >= 0.80)
print(f"List: {list(generator)}")
