import unittest
from main import summarize_shots

class ShotTests(unittest.TestCase):
    def test_groups_scenes(self):
        rows=[{"scene":"1","take":"1","shot":"A","setup":"Wide","lens":"35mm","notes":"Clean"},
              {"scene":"2","take":"1","shot":"B","setup":"Close","lens":"50mm","notes":""}]
        r=summarize_shots(rows)
        self.assertEqual((r["scene_count"],r["take_count"]),(2,2))
    def test_duplicate_key(self):
        row={"scene":"1","take":"1","shot":"A","setup":"W","lens":"35"}
        self.assertTrue(any("duplicate" in x for x in summarize_shots([row,row])["errors"]))
if __name__=="__main__": unittest.main()
