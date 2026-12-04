workers = [(2,1.),(6,3.)]
gradient = sum(n*g for n,g in workers)/sum(n for n,g in workers)
weight,rate = 1.,.1
print(gradient,weight-rate*gradient)
