import unittest
from speaking_loop.characters import PERSONAS,CHARACTERS,messages,relationship_guidance
from speaking_loop.core import Profile
class PersonaTests(unittest.TestCase):
    def test_personas(self):
        self.assertEqual(set(PERSONAS),set(CHARACTERS))
        self.assertEqual(len({p["name"] for p in PERSONAS.values()}),5)
        for key,p in PERSONAS.items():
            self.assertIn(p["name"],messages(Profile("a","ko","ja"),key,"restaurant","hello")[0]["content"])
    def test_relationship(self):
        self.assertIn("New",relationship_guidance(0,0))
        self.assertIn("Returning",relationship_guidance(10,1))
        self.assertIn("Established",relationship_guidance(10,3))
