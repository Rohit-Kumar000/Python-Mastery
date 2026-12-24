def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_kwargs(name="rohit", power="invisible")
print_kwargs(name="rohit")
print_kwargs(name="rohit", power="invisible", enemy = "riya")