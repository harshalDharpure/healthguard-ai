def run(choice):
    sequences = {"routine": [1.0, 1.1, .9, 1.2, 1.0], "impact": [1.0, 1.1, 3.2, .4, .5]}
    if choice not in sequences: raise ValueError("Unknown scenario")
    values = sequences[choice]; peak = max(values)
    return {"synthetic_acceleration_g": values, "peak_g": peak, "threshold_g": 2.5, "possible_impact": peak >= 2.5, "action": "Human review only; not an emergency or clinical decision"}
