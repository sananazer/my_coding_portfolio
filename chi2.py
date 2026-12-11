import numpy as np
from scipy.stats import chi2_contingency
observed =np.array([[60,54,46,41],[40,44,53,57]])
chi2,p_value,dof,expected=chi2_contingency(observed,correction=False)
print("chi square statistics =",chi2)
print("P value =",p_value)
print("degree of freedom =",dof)
print("\n expected frequencies =",expected)
alpha=0.05
if p_value<alpha:
    print("\n Reject null hypothesis")
    print("Gender and education level are dependent")
else:
    print("\n Fail to reject null hypothesis")
    print("Gender and education level are independent")