for name,a,b in [('completion',30,35),('complaints',2,6)]:
    print(name, round(100*(b/100-a/100)), 'percentage points')
