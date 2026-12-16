from collections import namedtuple
#Classic Way
Experiment = namedtuple("Experiment", ["name", "accuracy", "f1", "params"])

exp1 = Experiment("Sample-101", 89, 0.1, 6)
exp2 = Experiment("Sample-102", 60, 0.1, 10)
exp3 = Experiment("Sample-103", 80, 0.2, 3)
exp4 = Experiment("Sample-104", 99, 0.3, 5)

experiment_list = exp1, exp2, exp3, exp4

print("################# CLASSIC WAY ####################")
print(experiment_list)

#Modern Way
from typing import NamedTuple

class Experiment(NamedTuple):
    name: str
    accuracy: int
    f1: float
    params: int

experiment_list = [
    Experiment("Sample-101", 89, 0.1, 6),
    Experiment("Sample-102", 60, 0.1, 10),
    Experiment("Sample-103", 80, 0.2, 3),
    Experiment("Sample-104", 99, 0.3, 5),
]

print("################# MODERN WAY ####################")
print(experiment_list)


#Best Experimenet By Accuracy
def best_experiment(experiment_list):
    best_experiment = experiment_list[0] if len(experiment_list) > 0 else None
    for experiment in experiment_list:
        if best_experiment is not None and experiment.accuracy > best_experiment.accuracy:
            best_experiment = experiment
    return best_experiment

#Lambda Way
print(max(experiment_list, key= lambda experiment: experiment.accuracy))

print("############## BEST EXPERIMENT ####################")
print(best_experiment(experiment_list))

#Sorted Experiment by F1
print(sorted(experiment_list, key=lambda experiment: experiment.f1, reverse=True))

#Creating & Printing Dict with key as experiment name and value will be their accuracy

print({experiment.name: experiment.accuracy for experiment in experiment_list})
print({experiment: experiment.accuracy for experiment in experiment_list})
