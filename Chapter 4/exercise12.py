def boost_dict(amount, data):
    for key in data:
        data[key] += amount


scores = {"math": 80, "science": 75, "english": 90}
boost_dict(5, scores)
print(scores)