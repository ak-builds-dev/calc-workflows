#checked with automated checks so that nobody has to remember to run tests by hanf and broken code doesn't sneak into main
# "continuous integration" on every change in code it combines to the new code into the main project
def add(a,b):
  return a+b
  
def sub(a,b):
  return a-b

def mul(a,b):
  return a*b

def div(a,b):
  if b==0:
    return "Cannot divide by 0"
  return a/b
