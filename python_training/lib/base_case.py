import json.decoder
from requests import Response

class BaseCase:
    def get_cookie (self, response: Response, cookie_name):
        assert cookie_name in response.cookies, f"{cookie_name}: Response is not a valid cookie"
        return response.cookies[cookie_name]

    def get_headers (self, response: Response, headers_name):
        assert headers_name in response.headers, f"{headers_name}: Response is not a valid header"
        return response.headers[headers_name]

    def get_json_value(self, response: Response, name):
        try:
            response_as_dict = response.json()
        except json.decoder.JSONDecodeError:
            assert False, f"{name}: Response is not a valid JSON. Response text is '{response.text}'"
        assert name in response_as_dict, f"Response JSON doesn`t have key '{name}'"
        return response_as_dict[name]