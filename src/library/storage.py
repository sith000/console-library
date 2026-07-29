class JsonStorage:
    def __init__(self, filename):
        self.filename = filename

    def save(self, data):
        import json
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent = 4)

    def load(self):
        import json
        try:
            with open (self.filename, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return None
        return []