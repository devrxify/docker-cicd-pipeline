from instance_monitor import hot_instances

def test_running_above_90_is_flagged():
    instances = [{"id": "1-1", "state": "running", "cpu":95}]
    assert hot_instances(instances) == ["1-1"]

    
def test_running_at_90_is_not_flagged():
    instances = [{"id": "1-1", "state": "running", "cpu":90}]
    assert hot_instances(instances) == []


def test_stopped_at_95_is_not_flagged():
    instances = [{"id":"1-1", "state":"stopped", "cpu":95}]
    assert hot_instances(instances) == []


