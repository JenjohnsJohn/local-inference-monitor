import unittest
import app


class Tests(unittest.TestCase):
    def test_tail(self):
        self.assertEqual(app.summary([10,30,None]), {"ok":2,"failed":1,"p95_ms":30})
        self.assertEqual(app.summary(range(1,101))["p95_ms"],95)
        self.assertIsNone(app.summary([None])["p95_ms"])
        with self.assertRaises(ValueError):
            app.summary([-1])
