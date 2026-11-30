from src.matching import load, rank
for s in load('student_profiles.csv'):
    r=rank(s,load('internships.csv'))
    baseline=sorted(r,key=lambda j:(-j['baseline'],j['internship_id']))
    def role_at_5(rows): return sum(j['category']==s['preferred_role'] for j in rows[:5])/5
    print(s['student_id'], 'weighted role@5:',role_at_5(r),'baseline role@5:',role_at_5(baseline))
