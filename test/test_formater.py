import json
import unittest
import xml.etree.ElementTree as ET
from hello_world.formater import (
    JSON,
    PLAIN,
    PLAIN_LO,
    PLAIN_UP,
    XML,
    format_to_json,
    format_to_xml,
    get_formatted,
    plain_text,
    plain_text_lower_case,
    plain_text_upper_case,
)


class TestFormater(unittest.TestCase):
    def test_plain_text(self):
        self.assertEqual(plain_text("Hello", "Jan"), "Jan Hello")

    def test_plain_uppercase(self):
        r = plain_text_upper_case("wwww", "EEEMSG")
        self.assertEqual(r, "EEEMSG WWWW")

    def test_plain_lowercase(self):
        r = plain_text_lower_case("HeLLo", "JaN")
        self.assertEqual(r, "jan hello")

    def test_format_to_json(self):
        r = format_to_json("Hello World!", "Tymoteusz")
        data = json.loads(r)
        self.assertEqual(data, {"imie": "Tymoteusz", "msg": "Hello World!"})

    def test_format_to_xml(self):
        r = format_to_xml("Hello World!", "Tymoteusz")
        root = ET.fromstring(r)
        self.assertEqual(root.tag, "greetings")
        self.assertEqual(root.find("name").text, "Tymoteusz")
        self.assertEqual(root.find("msg").text, "Hello World!")

    def test_get_formatted(self):
        self.assertEqual(
            get_formatted("Hi", "Ala", PLAIN), "Ala Hi"
        )
        self.assertEqual(
            get_formatted("Hi", "Ala", PLAIN_UP), "ALA HI"
        )
        self.assertEqual(
            get_formatted("Hi", "Ala", PLAIN_LO), "ala hi"
        )
        self.assertEqual(
            json.loads(get_formatted("Hi", "Ala", JSON)),
            {"imie": "Ala", "msg": "Hi"}
        )
        self.assertEqual(
            get_formatted("Hi", "Ala", XML),
            "<greetings><name>Ala</name><msg>Hi</msg></greetings>"
        )
        self.assertEqual(get_formatted("Hi", "Ala", "unknown"), "")
