# ==========================================================
# PYTHON BLUEPRINT
# Chapter 09 : Sets
# ==========================================================


# ==========================================================
# 1. Sets
# ==========================================================

"""
Sets
"""

#! Sets are unordered, mutable collections that store only unique elements.



# ==========================================================
# 2. Creating Sets
# ==========================================================

numbers = {1, 2, 3, 4, 5}

print(numbers)


#! Duplicate values are automatically removed.

duplicate_numbers = {1, 2, 2, 3, 3, 4, 5}

print(duplicate_numbers)



# ==========================================================
# 3. Empty Set
# ==========================================================

#! {} creates an empty dictionary, not a set.

empty_set = set()

print(type(empty_set))

empty_dictionary = {}

print(type(empty_dictionary))



# ==========================================================
# 4. Adding Elements
# ==========================================================

numbers.add(6)

print(numbers)



# ==========================================================
# 5. Removing Elements
# ==========================================================

numbers.remove(6)

print(numbers)

numbers.discard(10)      # Does not raise an error if element is absent.



# ==========================================================
# 6. Set Operations
# ==========================================================

set1 = {1, 2, 3, 4}

set2 = {3, 4, 5, 6}


print("Union :", set1 | set2)

print("Intersection :", set1 & set2)

print("Difference :", set1 - set2)

print("Symmetric Difference :", set1 ^ set2)



# ==========================================================
# 7. Membership Testing
# ==========================================================

print(3 in set1)

print(10 not in set1)



# ==========================================================
# Additional Notes
# ==========================================================

#! Properties of Sets

"""
✓ Unordered

✓ Mutable

✓ Unique Elements Only

✓ No Indexing

✓ No Slicing
"""


#! Common Set Methods

"""
add()

remove()

discard()

pop()

clear()

copy()

union()

intersection()

difference()

symmetric_difference()

update()
"""


#! remove() vs discard()

"""
remove()

Raises KeyError if element does not exist.


discard()

Does nothing if element is absent.
"""


#! Set Operations

"""
Union                    |

Intersection             &

Difference               -

Symmetric Difference     ^
"""


#! When to Use Sets?

"""
Use sets when

• Duplicate values are not required.

• Fast membership testing is needed.

• Mathematical set operations are required.
"""


#! Interview Corner

"""
Q. Why can't we use indexing in sets?

Ans.

Because sets are unordered collections.

Since elements have no fixed position,
operations like set[0] are not possible.
"""


#! Quick Revision

"""
Set

↓

Unordered

↓

Mutable

↓

Unique Elements

↓

No Indexing

↓

Fast Lookup
"""