import json

class JSONTransformer:
    def __init__(self, data):
        self.data = data

    def transform(self):
        transformed_data = {}
        for key, value in self.data.items():
            if isinstance(value, dict):
                transformed_data[key] = self.transform_dict(value)
            elif isinstance(value, list):
                transformed_data[key] = self.transform_list(value)
            else:
                transformed_data[key] = value
        return transformed_data

    def transform_dict(self, data):
        transformed_data = {}
        for key, value in data.items():
            if isinstance(value, dict):
                transformed_data[key] = self.transform_dict(value)
            elif isinstance(value, list):
                transformed_data[key] = self.transform_list(value)
            else:
                transformed_data[key] = value
        return transformed_data

    def transform_list(self, data):
        transformed_data = []
        for item in data:
            if isinstance(item, dict):
                transformed_data.append(self.transform_dict(item))
            elif isinstance(item, list):
                transformed_data.append(self.transform_list(item))
            else:
                transformed_data.append(item)
        return transformed_data

    def to_json(self):
        return json.dumps(self.transform())

data = {
    "name": "John",
    "age": 30,
    "address": {
        "street": "123 Main St",
        "city": "Anytown",
        "state": "CA",
        "zip": "12345"
    },
    "interests": [
        "reading",
        "hiking",
        "coding"
    ]
}

transformer = JSONTransformer(data)
print(transformer.to_json())

data2 = {
    "name": "Jane",
    "age": 25,
    "address": {
        "street": "456 Elm St",
        "city": "Othertown",
        "state": "NY",
        "zip": "67890"
    },
    "interests": [
        "music",
        "art",
        "travel"
    ]
}

transformer2 = JSONTransformer(data2)
print(transformer2.to_json())

def main():
    data = {
        "name": "John",
        "age": 30,
        "address": {
            "street": "123 Main St",
            "city": "Anytown",
            "state": "CA",
            "zip": "12345"
        },
        "interests": [
            "reading",
            "hiking",
            "coding"
        ]
    }
    transformer = JSONTransformer(data)
    print(transformer.to_json())

if __name__ == "__main__":
    main()