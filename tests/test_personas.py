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

class StoryDirectionTests(unittest.TestCase):
    def test_all_branches(self):
        from speaking_loop.characters import CHARACTERS,story_direction
        from speaking_loop.journey import CHOICES
        for context,choices in CHOICES.items():
            directions={story_direction(character,context,{context:choice}) for character in CHARACTERS for choice in choices}
            self.assertEqual(len(directions),10)
        self.assertEqual(story_direction("friend","cafe",{"hotel":"ask_towel"}),"")
