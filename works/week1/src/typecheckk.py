# Using type hints

def headline(text: str, align: bool = True) -> str:
    if align:
        return f"{text.title()}\n{'-' * len(text)}"
    else:
        return f" {text.title()} ".center(50, "o")
    
print(headline("python type checking"))

print(headline("python type checking", align=False))


# Using mypy

# Install mypy 
# run mypy <filename> 
# mypy would check if the types are correct
# 

# Trying it out myself 

def sum(a: int,b: int) -> int:
    c = a+b
    return c

print(sum(1,2))