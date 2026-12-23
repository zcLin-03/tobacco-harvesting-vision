import unittest

from localize import locate, direction


class ProjectionTests(unittest.TestCase):
    def test_highest_confidence(self):
        point, axes = locate([(100, 100, 5, 9, .3), (360, 220, 4, 8, .9)],
                             lambda u, v: {(360, 220): 1000}[u, v])
        self.assertEqual(axes, (1, -1))
        self.assertAlmostEqual(point[0], .07127, places=4)
        self.assertAlmostEqual(point[1], -.03699, places=4)
        self.assertEqual(point[2], 1)

    def test_deadband(self):
        self.assertEqual([direction(x) for x in (-.01, -.009, 0, .009, .01)], [-1, 0, 0, 0, 1])
        self.assertEqual(locate([(320, 240, 8, 10, .7)], lambda u, v: 600)[1], (0, 0))

    def test_invalid_depth(self):
        for d in (0, -1, None, float("nan")):
            self.assertIsNone(locate([(32, 40, 8, 10, .7)], lambda u, v: d))

    def test_bounds_before_lookup(self):
        for boxes in ([], [(640, 50, 8, 11, .5)], [(19, -1, 8, 11, .9)]):
            self.assertIsNone(locate(boxes, lambda u, v: self.fail("Invalid pixel")))

