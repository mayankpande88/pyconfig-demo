from app import config_value


# These tests cover config_value only. They never call load_config, so they never
# exercise yaml.load — which is exactly why the PyYAML 6.0 breaking change stays
# invisible to CI while breaking load_config at runtime.
def test_config_value_reads_key():
    assert config_value({"region": "eastus"}, "region") == "eastus"


def test_config_value_default():
    assert config_value({}, "missing", "fallback") == "fallback"


def test_config_value_non_dict():
    assert config_value(None, "any", "d") == "d"
