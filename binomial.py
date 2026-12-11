import math
n=6
p=0.25
q=1-p
x=4
p_exactly_4_successes=math.comb(n,x)*(p**x)*(q**(n-x))
p_atleast_one_success=1-(q**n)
print("probability of exactly 4 successes=",p_exactly_4_successes)
print("probability of atleast one successe==",p_atleast_one_success)