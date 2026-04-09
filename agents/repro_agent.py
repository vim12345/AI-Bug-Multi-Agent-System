import os

class ReproAgent:
    def run(self, state):
        os.makedirs("outputs", exist_ok=True)

        code = '''
def predict(x):
    return x + 10

if __name__ == "__main__":
    x = None
    predict(x)
'''

        with open("outputs/repro_test.py", "w") as f:
            f.write(code)

        state["repro_file"] = "outputs/repro_test.py"
        return state