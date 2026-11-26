ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# your code here
ft_list[1] = 'World!'  # by index
ft_tuple2 = ("Hello", "France!")  # immutable
ft_tuple = ft_tuple2
ft_set.remove("tutu!"), ft_set.add("Paris!")  # remove and add
ft_dict["Hello"] = "42Paris!"  # by the key

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
