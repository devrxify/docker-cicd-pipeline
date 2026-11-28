def hot_instances (instances):
    flagged  = []
    for i in instances:
        if i["state"] == "running" and  i["cpu"] >= 90:
            flagged.append(i["id"])
    return flagged

if __name__ == "__main__":
    data = [
            {"id": "1-1111", "state": "running", "cpu": 95},
            {"id": "2-2222", "state": "running", "cpu": 96},
            {"id": "3-3333", "state": "stopped", "cpu": 97}
            ]
    print(hot_instances(data))



