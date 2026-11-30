import unittest
from src.matching import load, rank, skills
class Tests(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(len(load('internships.csv')),100)
        self.assertEqual(len(load('student_profiles.csv')),15)
    def test_alias(self):
        self.assertEqual(skills('JS; Microsoft Excel'),{'javascript','excel'})
    def test_rank(self):
        for s in load('student_profiles.csv'):
            r=rank(s,load('internships.csv'))
            self.assertEqual(len(r),100)
            self.assertTrue(all(0<=j['score']<=100 for j in r))
            self.assertEqual([j['score'] for j in r],sorted([j['score'] for j in r],reverse=True))
    def test_perfect(self):
        j=load('internships.csv')[0]
        s=dict(load('student_profiles.csv')[0],skills=j['skills'],preferred_role=j['category'],preferred_location=j['location'],preferred_season=j['season'])
        self.assertEqual(rank(s,[j])[0]['score'],100)
if __name__=='__main__': unittest.main()
