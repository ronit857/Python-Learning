"""1. undordered (no indexing)
2. mutable (can add,but cannot change)
3. unique elements (no dublicates)
4. heterogeneous (can conatain different data types)"""
# a = []
# b = {}
# c = set() type conversion
# creating a set 
# s = set() empty set
s = {1,2,3,4,5}
print(type(s))

# methods in sets
"""
1. add()
2.update()
3.remove()
4.discard()
5.pop()
6.clear()
"""



# add() for adding single elements/value
# s ={1,2,3,4,5,6,7}
# s.add(8)

# #2. update() for adding multiple elements/values
# s.update([7,8,9])
# print(s)

# #3.remove() if value is not presents we get an error
# s.remove(1)
# print(s)

# #4. discard()
# s.discard(10)
# print(s)

#5. pop() remove  elements from the set
print(s.pop())

# 6. clear() removes all the elements and give us empty set.
s.clear()
print(s)
"""
1.intersection
2.union
3.difference
4.
"""

s1 = {1,2,3,4}
s2 = {2,3,4,6}
print(f"intersection :{s1.intersection(s2)}") # commom value
print(f"union: {s1.union(s2)}") # all vaue given in output
print(f"difference:{s1.difference(s2)}")
print(f"symmertric difference:{s1.symmetric_difference(s2)}")

# frozen set 
fs = {10,20,30,40,50}
fs = frozenset(fs) # frozenset is a function
# fs.add(60)
# fs.remove(10)
print(fs)





