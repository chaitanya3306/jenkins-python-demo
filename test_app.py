from app import greet

def test_greet():
    assert greet("Chaitanya") == "Hello, Chaitanya! Jenkins is working."

if __name__ == "__main__":
    test_greet()
    print("All tests passed!")