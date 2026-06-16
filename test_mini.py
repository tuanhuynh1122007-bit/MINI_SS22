from mini import calculate_final_shipping 

def test_shipping ():
    assert calculate_final_shipping (3.5,25,"express")

def test_final ():
    assert calculate_final_shipping (2.0,-5,"standard") 