from lab3.py import insurance

def test_insurance():
    assert insurance("nikil","50","10000")=="name=nikil\nage=50\namount=10000\npremium=300.0\n"