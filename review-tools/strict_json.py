"""Parse retained JSON without ambiguous duplicate keys or non-JSON constants."""
import json


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON object key: ' + key)
        result[key] = value
    return result


def _constant(value):
    raise ValueError('Non-JSON numeric constant: ' + value)


def loads(data):
    return json.loads(data, object_pairs_hook=_object, parse_constant=_constant)
