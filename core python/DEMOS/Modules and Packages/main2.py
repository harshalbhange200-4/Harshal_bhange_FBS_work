#1. Direct import 
import packages.module1
packages.module1.Demo1()
print(packages.module1.m1)

#2. alice name import 
import packages.module1 as d
d.Demo1()
print(d.m1)

#3. from packagesname . module name import mumber 
from packages.module2 import Demo2
Demo2()
#4. from packagesname . module name import mumbers
from packages.module2 import Demo2,m2
Demo2()
print(m2)