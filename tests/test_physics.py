import unittest
from physics.dave import Dave

class TestPhysics(unittest.TestCase):
    def test_jump(self):
        dave = Dave()
        dave.jump()
        self.assertTrue(dave.is_jumping)
    
    def test_gravity(self):
        dave = Dave()
        initial_y = dave.position.y
        dave.update()
        self.assertGreater(dave.position.y, initial_y)