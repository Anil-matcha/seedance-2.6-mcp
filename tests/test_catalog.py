import unittest

from server_core import TOOLS, build_request


class Seedance26CatalogTests(unittest.TestCase):
    def test_catalog_is_focused(self):
        names = {tool["name"] for tool in TOOLS}
        self.assertEqual(
            names,
            {
                "seedance_2_6_text_to_video",
                "seedance_2_6_image_to_video",
                "seedance_2_6_reference_to_video",
                "muapi_predict_result",
                "muapi_account_balance",
            },
        )

    def test_text_to_video_endpoint_and_payload(self):
        endpoint, payload = build_request(
            "seedance_2_6_text_to_video",
            {"prompt": "A paper boat on a stream", "resolution": "720p", "seed": 42},
        )
        self.assertEqual(endpoint, "seedance-2.6-text-to-video")
        self.assertEqual(payload["resolution"], "720p")
        self.assertEqual(payload["seed"], 42)

    def test_image_to_video_requires_image(self):
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_image_to_video", {"prompt": "Move"})

    def test_rejects_bad_resolution_and_unknown_args(self):
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_text_to_video", {"prompt": "x", "resolution": "8k"})
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_text_to_video", {"prompt": "x", "endpoint": "evil"})

    def test_reference_limits(self):
        with self.assertRaises(ValueError):
            build_request(
                "seedance_2_6_reference_to_video",
                {"prompt": "x", "videos_list": ["https://e.com/v.mp4"] * 7},
            )


if __name__ == "__main__":
    unittest.main()
