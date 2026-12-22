import unittest
from model import ROOT, analyse, parse_csv, read_rows, validate

class Tests(unittest.TestCase):
    def test_training_validation_disjoint(self):
        train={r["review"].lower() for r in read_rows(ROOT/"training_reviews.csv")}
        val={r["review"].lower() for r in read_rows(ROOT/"validation_reviews.csv")}
        self.assertEqual(len(train),108)
        self.assertEqual(len(val),30)
        self.assertFalse(train & val)
    def test_sample_accounting(self):
        result=analyse(parse_csv((ROOT/"sample_reviews.csv").read_text()))
        self.assertEqual(result["total"],30)
        self.assertEqual(sum(result["sentiments"].values()),30)
        self.assertEqual(sum(x["count"] for x in result["issues"]),result["sentiments"]["Negative"])
        self.assertEqual(sum(x["total"] for x in result["products"]),30)
        self.assertEqual(sum(x["negative"] for x in result["products"]),result["sentiments"]["Negative"])
    def test_validation(self):
        v=validate()
        self.assertEqual(v["total"],30)
        self.assertEqual(v["sentiment_correct"],27)
        self.assertEqual(v["topic_correct"],29)
    def test_invalid_csv(self):
        for raw in ("name,text\nabc,def","product,review\n","product,review\nA,"):
            with self.assertRaises(ValueError): parse_csv(raw)
    def test_new_review(self):
        x=analyse(parse_csv("product,review\nDeck box,The plastic cracked and the hinge broke."))
        self.assertEqual(x["rows"][0]["sentiment"],"Negative")
        self.assertEqual(x["rows"][0]["topic"],"Durability")
    def test_unfamiliar(self):
        x=analyse(parse_csv("product,review\nDeck box,blorptastic qzx"))
        self.assertTrue(x["rows"][0]["review_needed"])
if __name__=="__main__":unittest.main()
