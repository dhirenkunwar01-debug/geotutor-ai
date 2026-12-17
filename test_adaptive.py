
from adaptive import AdaptiveLearning

learner = AdaptiveLearning()

print("GeoTutor AI - Adaptive Learning Test")
print("-----------------------------------")

print("Starting Difficulty:", learner.get_difficulty())

print("After Correct Answer:", learner.update_difficulty(True))

print("After Another Correct Answer:", learner.update_difficulty(True))

print("After Incorrect Answer:", learner.update_difficulty(False))

print("After Another Incorrect Answer:", learner.update_difficulty(False))

print("\nLearner Progress:")

for key, value in learner.get_progress().items():
    print(f"{key}: {value}")
