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
                "seedance_2_6_first_last_frame",
                "seedance_2_6_reference_to_video",
                "seedance_2_6_video_edit",
                "seedance_2_6_video_extend",
                "muapi_predict_result",
                "muapi_account_balance",
            },
        )

    def test_text_to_video_endpoint_and_payload(self):
        endpoint, payload = build_request(
            "seedance_2_6_text_to_video",
            {"prompt": "A paper boat on a stream", "resolution": "1080p", "duration": 8, "seed": 42},
        )
        self.assertEqual(endpoint, "seedance-2.6-intl-text-to-video")
        self.assertEqual(payload["resolution"], "1080p")
        self.assertEqual(payload["seed"], 42)
        self.assertNotIn("tier", payload)

    def test_spicy_tier_routes_to_spicy_endpoint(self):
        endpoint, payload = build_request("seedance_2_6_video_extend", {"prompt": "x", "video_url": "https://e.com/v.mp4", "tier": "spicy"})
        self.assertEqual(endpoint, "seedance-2.6-spicy-video-extend")
        self.assertNotIn("tier", payload)

    def test_standard_tier_routes_to_standard_endpoint(self):
        endpoint, _ = build_request("seedance_2_6_text_to_video", {"prompt": "x", "tier": "standard"})
        self.assertEqual(endpoint, "seedance-2.6-text-to-video")

    def test_all_modes_map_to_intl_endpoints(self):
        cases = {
            "seedance_2_6_image_to_video": ({"prompt": "x", "image_url": "https://e.com/a.png"}, "seedance-2.6-intl-image-to-video"),
            "seedance_2_6_first_last_frame": ({"prompt": "x", "images_list": ["https://e.com/a.png", "https://e.com/b.png"]}, "seedance-2.6-intl-first-last-frame"),
            "seedance_2_6_reference_to_video": ({"prompt": "x", "images_list": ["https://e.com/a.png"]}, "seedance-2.6-intl-reference-to-video"),
            "seedance_2_6_video_edit": ({"prompt": "x", "video_url": "https://e.com/v.mp4"}, "seedance-2.6-intl-video-edit"),
        }
        for tool, (args, expected) in cases.items():
            self.assertEqual(build_request(tool, args)[0], expected)

    def test_image_to_video_requires_image(self):
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_image_to_video", {"prompt": "Move"})

    def test_rejects_bad_resolution_duration_and_unknown_args(self):
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_text_to_video", {"prompt": "x", "resolution": "480p"})
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_text_to_video", {"prompt": "x", "duration": 31})
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_text_to_video", {"prompt": "x", "duration": 3})
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_text_to_video", {"prompt": "x", "endpoint": "evil"})

    def test_reference_limits(self):
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_reference_to_video", {"prompt": "x", "videos_list": ["https://e.com/v.mp4"] * 6})
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_reference_to_video", {"prompt": "x"})

    def test_first_last_frame_needs_two_images(self):
        with self.assertRaises(ValueError):
            build_request("seedance_2_6_first_last_frame", {"prompt": "x", "images_list": ["https://e.com/a.png"]})


if __name__ == "__main__":
    unittest.main()
