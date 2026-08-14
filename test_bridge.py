import json
import unittest

from ask_helena_bridge import _decode_response, _error, _request_id


class BridgeTests(unittest.TestCase):
    def test_preserves_json_response(self) -> None:
        payload = b'{"jsonrpc":"2.0","id":1,"result":{"serverInfo":{"title":"Ask Helena"}}}'
        self.assertEqual(_decode_response(payload, "application/json"), payload)

    def test_extracts_streamable_http_sse_data(self) -> None:
        payload = b'event: message\ndata: {"jsonrpc":"2.0","id":1,"result":{}}\n\n'
        self.assertEqual(
            json.loads(_decode_response(payload, "text/event-stream")),
            {"jsonrpc": "2.0", "id": 1, "result": {}},
        )

    def test_error_is_bounded_json_rpc(self) -> None:
        self.assertEqual(
            json.loads(_error(7, -32603, "Upstream unavailable")),
            {
                "jsonrpc": "2.0",
                "id": 7,
                "error": {"code": -32603, "message": "Upstream unavailable"},
            },
        )

    def test_request_id_does_not_invent_an_identifier(self) -> None:
        self.assertIsNone(_request_id(["not", "an", "object"]))


if __name__ == "__main__":
    unittest.main()
