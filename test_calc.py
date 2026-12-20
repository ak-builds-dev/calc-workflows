from calc import add, div, mul, sub

def test_add():
  assert add(2,3) == 5
  assert add(-1,1) == 0

def test_sub():
  assert sub(10,4)==6
  assert sub(3,5) == -2

def test_mul():
  assert mul(4,5) == 20
  assert mul(-2,3) == -10 

def test_div():
  assert div(10,2)==5
  assert div(5,2)==2.5
  assert div(5,0)== "Cannot divide by 0"
