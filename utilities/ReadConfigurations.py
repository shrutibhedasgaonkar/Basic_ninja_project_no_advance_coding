from configparser import ConfigParser
import os


def read_configurations(category, key):
    config = ConfigParser()
    # folder where ReadConfigurations.py lives
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # go up one level to project root, then into configurations
    ini_path = os.path.join(base_dir, "..", "configurations", "config.ini")
    config.read(ini_path)
    return config.get(category, key)
