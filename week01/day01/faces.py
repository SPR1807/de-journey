def main():
    text = input("How is your day ")
    print(convert(text))

def convert(text):
    return text.replace(":)", "🙂").replace(":(", "🙁")

main()