import yaml


class Config:

    def __init__(self, path=None):

        self.data = {}

        if path:

            with open(path) as f:
                self.data = yaml.safe_load(f)

    def get(self, key, default=None):

        return self.data.get(key, default)
