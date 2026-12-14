ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}


ft_list[1] = 'World!'  # by index
ft_tuple2 = ("Hello", "France!")  # immutable: we have to create a new tuple
ft_tuple = ft_tuple2

# SET
# there are two possible solutions in this case:
# either use the remove and add methods, or a specific patch for this exercise.

# REMOVE AND ADD
# A set is an unordered type: its elements are arranged by their hash
# (a number calcutate from their value)
# For security reasons, Python change this calculation every time
# the program runs, so the order may change from one run to another.
# One time we can get: {'Hello', 'Paris!'} (as shown in the subject)
# and the other time: {'Paris!', 'Hello'}
# ft_set.remove("tutu!")
# ft_set.add("Paris!")

# SPECIFIC PATCH FOR {'Hello', 'Paris!'} (in this order)
# We use a class that bahave like a set and we force the elements
# to be sorted when printed.
# It works here because, in alphabetical order, H come before P

class OrderedLikeSet(set):
    def __str__(self):
        return "{" + str(sorted(self))[1:-1] + "}"

ft_set = OrderedLikeSet(ft_set)
ft_set.remove("tutu!")
ft_set.add("Paris!")


ft_dict["Hello"] = "42Paris!"  # by the key

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
