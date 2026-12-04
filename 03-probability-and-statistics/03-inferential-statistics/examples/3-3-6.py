for a,b,logged_a,logged_b in [(500,500,500,500),(620,380,620,380),(500,500,500,400)]:
    expected = (a+b)/2
    statistic = (a-expected)**2/expected + (b-expected)**2/expected
    print(statistic, a-logged_a, b-logged_b)
